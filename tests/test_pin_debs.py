import contextlib
import hashlib
import importlib.util
import io
import json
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
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.directory = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)
        for component in pin_debs.COMPONENTS:
            self.make_artifact(component, "1.2.0")

    def make_artifact(self, component, version):
        package = "open-audioctl" if component == "daemon" else f"open-audioctl-driver-{component}"
        filename = f"{package}_{version}-1_amd64.deb"
        payload = f"test artifact: {filename}\n".encode()
        self.directory.joinpath(filename).write_bytes(payload)
        digest = hashlib.sha256(payload).hexdigest()
        self.directory.joinpath(filename + ".sha256").write_text(
            f"{digest}  {filename}\n", encoding="utf-8"
        )

    def metadata(self, command, **_kwargs):
        path = Path(command[2])
        key = command[-1]
        package = path.name.split("_", 1)[0]
        return {
            "Package": package,
            "Version": path.name.split("_", 1)[1].removesuffix("_amd64.deb"),
            "Architecture": "amd64",
        }[key]

    def test_mixed_component_versions_emit_one_complete_module(self):
        self.make_artifact("fifine", "1.0.0")
        self.make_artifact("technics", "1.2.1")
        argv = [
            str(SCRIPT),
            "1.2.0",
            str(self.directory),
            "--component",
            "fifine=1.0.0",
            "--component",
            "technics=1.2.1",
        ]
        output = io.StringIO()
        with mock.patch.object(sys, "argv", argv), mock.patch.object(
            pin_debs.subprocess, "check_output", side_effect=self.metadata
        ), contextlib.redirect_stdout(output):
            pin_debs.main()
        prefix = ".pragma library\nconst PACKAGES = "
        self.assertTrue(output.getvalue().startswith(prefix))
        packages = json.loads(output.getvalue()[len(prefix):].removesuffix(";\n"))
        by_driver = {entry["driverId"]: entry for entry in packages}
        self.assertEqual(set(by_driver), {"", "razer", "sony", "soundcore", "technics", "fifine"})
        self.assertEqual(by_driver["fifine"]["tag"], "v1.0.0")
        self.assertEqual(by_driver["technics"]["version"], "1.2.1-1")
        self.assertEqual(by_driver["razer"]["version"], "1.2.0-1")

    def test_checksum_sidecar_must_match_artifact(self):
        path = self.directory / "open-audioctl-driver-fifine_1.2.0-1_amd64.deb.sha256"
        path.write_text("0" * 64 + "  open-audioctl-driver-fifine_1.2.0-1_amd64.deb\n", encoding="utf-8")
        with mock.patch.object(pin_debs.subprocess, "check_output", side_effect=self.metadata):
            with self.assertRaisesRegex(ValueError, "does not match"):
                pin_debs.pin(self.directory, "1.2.0", "fifine")

    def test_missing_sidecar_is_rejected(self):
        self.directory.joinpath("open-audioctl_1.2.0-1_amd64.deb.sha256").unlink()
        with mock.patch.object(pin_debs.subprocess, "check_output", side_effect=self.metadata):
            with self.assertRaisesRegex(ValueError, "missing regular file"):
                pin_debs.pin(self.directory, "1.2.0", "daemon")

    def test_invalid_and_duplicate_overrides_are_rejected(self):
        with self.assertRaises(ValueError):
            pin_debs.component_versions("1.2.0", ["unknown=1.0.0"])
        with self.assertRaises(ValueError):
            pin_debs.component_versions("1.2.0", ["fifine=1.0.0", "fifine=1.0.1"])


if __name__ == "__main__":
    unittest.main()
