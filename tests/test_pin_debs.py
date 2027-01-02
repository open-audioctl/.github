import contextlib
import hashlib
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).parents[1] / "scripts" / "pin-debs.py"
SPEC = importlib.util.spec_from_file_location("pin_debs", SCRIPT)
pin_debs = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(pin_debs)


class PinDebsTest(unittest.TestCase):
    revision = "0123456789abcdef0123456789abcdef01234567"
    fifine = "open-audioctl-driver-fifine"
    tracking_ref = ("rev-parse", "--verify", "refs/remotes/origin/master")

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.directory = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)
        self.aur_root = self.directory / "aur"
        self.aur_metadata: dict[str, dict[tuple[str, ...], str]] = {}
        for component in pin_debs.COMPONENTS:
            self.make_artifact(component, "1.2.0")

    def make_artifact(self, component: str, version: str, pkgrel: str = "1") -> None:
        package = "open-audioctl" if component == "daemon" else f"open-audioctl-driver-{component}"
        filename = f"{package}_{version}-1_amd64.deb"
        payload = f"test artifact: {filename}\n".encode()
        self.directory.joinpath(filename).write_bytes(payload)
        digest = hashlib.sha256(payload).hexdigest()
        self.directory.joinpath(filename + ".sha256").write_text(
            f"{digest}  {filename}\n", encoding="utf-8"
        )

        repo = self.aur_root / package
        repo.mkdir(parents=True, exist_ok=True)
        (repo / ".SRCINFO").write_text("pkgbase = dirty\n", encoding="utf-8")
        self.aur_metadata[package] = {
            ("remote", "get-url", "origin"): f"https://aur.archlinux.org/{package}.git\n",
            self.tracking_ref: f"{self.revision}\n",
            ("show", f"{self.revision}:.SRCINFO"): (
                f"pkgbase = {package}\n\tpkgver = {version}\n\tpkgrel = {pkgrel}\n"
                f"\tarch = x86_64\n\npkgname = {package}\n"
            ),
        }

    def metadata(self, command: list[str | Path], **_kwargs: object) -> str:
        path = Path(command[2])
        if command[:2] == ["git", "-C"]:
            self.assertEqual(path.parent, self.aur_root)
            result = self.aur_metadata[path.name].get(tuple(command[3:]))
            if result is None:
                raise subprocess.CalledProcessError(128, command)
            return result
        key = command[-1]
        package = path.name.split("_", 1)[0]
        return {
            "Package": package,
            "Version": path.name.split("_", 1)[1].removesuffix("_amd64.deb"),
            "Architecture": "amd64",
        }[key]

    def run_main(self, output: io.StringIO, *args: str) -> None:
        argv = [str(SCRIPT), "1.2.0", str(self.directory), *args]
        with mock.patch.object(sys, "argv", argv), mock.patch.object(
            pin_debs.subprocess, "check_output", side_effect=self.metadata
        ), contextlib.redirect_stdout(output):
            pin_debs.main()

    def test_mixed_component_versions_emit_one_complete_module(self) -> None:
        self.make_artifact("fifine", "1.0.0", "13")
        self.make_artifact("technics", "1.2.1")
        self.aur_metadata[self.fifine][("remote", "get-url", "origin")] = (
            f"ssh://aur@aur.archlinux.org/{self.fifine}.git\n"
        )
        output = io.StringIO()
        self.run_main(
            output, "--aur-root", str(self.aur_root),
            "--component", "fifine=1.0.0", "--component", "technics=1.2.1",
        )
        prefix = ".pragma library\nconst PACKAGES = "
        self.assertTrue(output.getvalue().startswith(prefix))
        packages = json.loads(output.getvalue()[len(prefix):].removesuffix(";\n"))
        by_driver = {entry["driverId"]: entry for entry in packages}
        self.assertEqual(set(by_driver), {"", "razer", "sony", "soundcore", "technics", "fifine"})
        self.assertEqual(by_driver["fifine"]["tag"], "v1.0.0")
        self.assertEqual(by_driver["technics"]["version"], "1.2.1-1")
        self.assertEqual(by_driver["razer"]["version"], "1.2.0-1")
        self.assertEqual(by_driver["fifine"]["version"], "1.0.0-1")
        self.assertEqual(by_driver["fifine"]["aurVersion"], "1.0.0-13")
        self.assertEqual(by_driver["technics"]["aurVersion"], "1.2.1-1")
        self.assertEqual(by_driver["razer"]["aurVersion"], "1.2.0-1")
        for entry in packages:
            self.assertEqual(entry["aurRevision"], self.revision)

    def assert_cli_failure(self, error: str, *args: str) -> None:
        output = io.StringIO()
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr), self.assertRaises(SystemExit) as result:
            self.run_main(output, *args)
        self.assertEqual(result.exception.code, 2)
        self.assertIn(error, stderr.getvalue())
        self.assertEqual(output.getvalue(), "")

    def test_aur_root_is_required(self) -> None:
        self.assert_cli_failure("required: --aur-root")

    def test_missing_aur_clone_is_rejected(self) -> None:
        self.assert_cli_failure("missing AUR clone", "--aur-root", str(self.directory))

    def test_invalid_aur_origin_or_revision_aborts_the_whole_module(self) -> None:
        metadata = self.aur_metadata[self.fifine]
        for command, value, error in (
            (("remote", "get-url", "origin"), "https://aur.archlinux.org/open-audioctl.git", "origin URL"),
            (("remote", "get-url", "origin"), f"https://aur.archlinux.org.example/{self.fifine}.git", "origin URL"),
            (self.tracking_ref, self.revision.upper(), "invalid AUR revision"),
            (self.tracking_ref, self.revision[:12], "invalid AUR revision"),
        ):
            with self.subTest(value=value), mock.patch.dict(metadata, {command: value}):
                self.assert_cli_failure(error, "--aur-root", str(self.aur_root))

    def test_missing_committed_srcinfo_aborts_the_whole_module(self) -> None:
        del self.aur_metadata[self.fifine][("show", f"{self.revision}:.SRCINFO")]
        self.assert_cli_failure(".SRCINFO", "--aur-root", str(self.aur_root))

    def test_invalid_committed_srcinfo_aborts_the_whole_module(self) -> None:
        metadata = self.aur_metadata[self.fifine]
        command = ("show", f"{self.revision}:.SRCINFO")
        srcinfo = metadata[command]
        for old, new, error in (
            (f"pkgbase = {self.fifine}", "pkgbase = wrong", "unexpected .SRCINFO pkgbase"),
            (f"pkgname = {self.fifine}", "pkgname = wrong", "unexpected .SRCINFO pkgname"),
            ("pkgver = 1.2.0", "pkgver = 1.2.1", "does not match release"),
            ("pkgrel = 1", "pkgrel = 0", "invalid .SRCINFO pkgrel"),
            ("pkgrel = 1", "pkgrel = 1.2", "invalid .SRCINFO pkgrel"),
            ("pkgrel = 1", "", "invalid .SRCINFO pkgrel"),
            ("pkgrel = 1", "pkgrel = 1\n\tpkgrel = 2", "duplicate .SRCINFO pkgrel"),
            ("pkgrel = 1", "pkgrel 1", "malformed .SRCINFO line"),
        ):
            with self.subTest(line=new), mock.patch.dict(metadata, {command: srcinfo.replace(old, new)}):
                self.assert_cli_failure(error, "--aur-root", str(self.aur_root))

    def test_checksum_sidecar_must_match_artifact(self) -> None:
        path = self.directory / "open-audioctl-driver-fifine_1.2.0-1_amd64.deb.sha256"
        path.write_text("0" * 64 + "  open-audioctl-driver-fifine_1.2.0-1_amd64.deb\n", encoding="utf-8")
        with mock.patch.object(pin_debs.subprocess, "check_output", side_effect=self.metadata):
            with self.assertRaisesRegex(ValueError, "does not match"):
                pin_debs.pin(self.directory, "1.2.0", "fifine", self.aur_root)

    def test_missing_sidecar_is_rejected(self) -> None:
        self.directory.joinpath("open-audioctl_1.2.0-1_amd64.deb.sha256").unlink()
        with mock.patch.object(pin_debs.subprocess, "check_output", side_effect=self.metadata):
            with self.assertRaisesRegex(ValueError, "missing regular file"):
                pin_debs.pin(self.directory, "1.2.0", "daemon", self.aur_root)

    def test_invalid_and_duplicate_overrides_are_rejected(self) -> None:
        with self.assertRaises(ValueError):
            pin_debs.component_versions("1.2.0", ["unknown=1.0.0"])
        with self.assertRaises(ValueError):
            pin_debs.component_versions("1.2.0", ["fifine=1.0.0", "fifine=1.0.1"])


if __name__ == "__main__":
    unittest.main()
