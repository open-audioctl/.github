# Security Policy

## Supported Versions

Security fixes are maintained on the latest `1.x` release line across the `open-audioctl` organization repositories.

| Version | Supported |
|---|---|
| `1.0.x` | Yes |
| `< 1.0` | No |

## Threat Model & Architectural Boundaries

- **`open-audioctld` runs strictly as an unprivileged user session service** (`systemd --user`, session D-Bus `io.github.open_audioctl.Daemon`), never as `root` and never via `sudo`.
- **Out-of-process drivers provide fault isolation, not a security sandbox.** Installing a third-party driver binary requires trusting its author. The daemon enforces strict manifest path confinement (`lib/open-audioctl/drivers` under the selected install prefix), file/directory permission checks, direct `execve` without a shell, bounded NDJSON framing (4 MiB), and bounded PNG asset transfer (2 MiB).
- **USB permissions (`udev`)** use narrow `SUBSYSTEM=="hidraw"`, exact `VID:PID`, interface-number matching, and `TAG+="uaccess"` — never `MODE="0666"`.
- **Firmware safety & disclaimer**: Every destructive or flashing operation requires explicit user confirmation (`confirmed: true`) checked before I/O, bounded regular-file reads for local images, pre-commit device/battery verification, and no automatic retry after an indeterminate write outcome. Firmware updates are still experimental and used strictly **at your own risk**; the authors are not responsible for bricked or damaged hardware and recommend using the official vendor apps whenever possible.
- **Secrets & privacy**: No real device MAC addresses, credentials, API keys, private CA certificates, or proprietary binaries are permitted in any repository. Cloud credentials (such as optional vendor SDM configs) live strictly in user-private `0600` files under `$XDG_CONFIG_HOME/open-audioctl/`.

## Reporting a Vulnerability

Please **do not** open a public GitHub issue for security vulnerabilities or firmware-bricking risks.

Instead:
1. Use GitHub **Private Vulnerability Reporting** (Security tab → *Report a vulnerability*) on the affected repository (`contract`, `daemon`, `driver-common`, `driver-*`, or `ui-plasma`).
2. Include the affected repository, version/commit, reproduction steps or proof-of-concept, and impact assessment.

We aim to acknowledge reports within 72 hours and coordinate a fix before public disclosure.
