<p align="center">
  <img src="../assets/logo.svg" alt="open-audioctl" width="660">
</p>

<p align="center">
  <a href="https://aur.archlinux.org/packages?K=open-audioctl"><img src="https://img.shields.io/aur/version/open-audioctl?label=AUR&logo=archlinux&logoColor=white&color=1793d1" alt="AUR"></a>
  <a href="https://github.com/open-audioctl/daemon/releases/latest"><img src="https://img.shields.io/github/v/release/open-audioctl/daemon?label=Ubuntu%2FDebian%20.deb&logo=ubuntu&logoColor=white&color=e95420" alt="Ubuntu/Debian .deb"></a>
  <a href="https://crates.io/search?q=open-audioctl"><img src="https://img.shields.io/crates/v/open-audioctl-contract?label=crates.io&logo=rust&logoColor=white&color=dea584" alt="crates.io"></a>
  <a href="https://github.com/open-audioctl/ui-plasma"><img src="https://img.shields.io/badge/KDE%20Plasma-6-1d99f3?logo=kde&logoColor=white" alt="KDE Plasma 6"></a>
  <a href="https://github.com/open-audioctl/contract"><img src="https://img.shields.io/badge/Contract-v1.0-0ea5e9" alt="Contract v1.0"></a>
  <a href="../LICENSE"><img src="https://img.shields.io/badge/License-MITNC--1.1-blue" alt="License: MITNC-1.1"></a>
</p>

<p align="center">
  <strong>One Linux audio interface for devices across brands</strong><br>
  Headphones · TWS earbuds · Gaming headsets · USB microphones · Audio interfaces
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## Why open-audioctl?

open-audioctl uses reverse-engineered protocols to control supported headphones, true wireless earbuds, USB microphones, and audio interfaces without proprietary vendor apps or Android APKs. The same Plasma widget and CLI work across brands.

Install only the drivers you need. Each runs in a separate process, so a driver failure is isolated from the rest of the system. The protocol libraries can also be reused in other projects.

## Architecture

```mermaid
flowchart LR
    UI["KDE Plasma widget"] <-->|D-Bus| Daemon["open-audioctld"]
    Omarchy["Omarchy widget"] <-->|session| CLI
    CLI["open-audioctl CLI"] <-->|D-Bus| Daemon
    Daemon <--> Sony["Sony driver"]
    Daemon <--> Tech["Technics driver"]
    Daemon <--> Razer["Razer driver"]
    Daemon <--> Soundcore["Soundcore driver"]
    Daemon <--> Ext["Third-party drivers"]
```

## Plasma 6 Client Preview

| Device Overview & Mixer | 10-Band Custom Equalizer | Settings & Firmware |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="Device Overview" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="Equalizer" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="Firmware & Settings" width="260"> |

## Quick Install

### Arch Linux (AUR)

For Plasma 6, run `paru -S open-audioctl-plasma` or `yay -S open-audioctl-plasma`. The package includes the base service as a dependency. You can also use [KDE Store](https://store.kde.org/p/2386000/) for the standalone mixer.

For Omarchy 4.5 or 4.6, run `omarchy plugin add https://github.com/open-audioctl/ui-omarchy.git --enable`. The [plugin guide](https://github.com/open-audioctl/ui-omarchy) covers the AUR and restoring the stock audio widget.

Connect a supported device, open **Sound**, choose **Install driver** or **Install components**, then review the packages before opening the terminal. For CLI-only use, install `open-audioctl` and run `open-audioctl suggest`.

### Ubuntu / Debian (`.deb`)

Install [the Plasma widget](https://github.com/open-audioctl/ui-plasma/releases/latest) on Debian 13 KDE or Kubuntu 26.04. It checks SHA-256 and package metadata before proposing a local APT transaction. Update the widget to get new release hashes. The [base and CLI](https://github.com/open-audioctl/daemon/releases/latest) also support Ubuntu 24.04. Native packages target amd64.

## Repositories

| Repository | Purpose | Packages / Crates |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | FIFINE AM8 microphone and BM66PRO lighting driver | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | Shared specification and driver verification tools | crates: `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | Shared driver libraries and Linux adapters | crates: `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | Linux session daemon and CLI | AUR & `.deb`: `open-audioctl` · crates: `open-audioctl-daemon`, `open-audioctl-cli` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | KDE Plasma 6 audio widget | AUR & `.deb`: `open-audioctl-plasma` |
| [`ui-omarchy`](https://github.com/open-audioctl/ui-omarchy) | Omarchy bar widget | Git and AUR `open-audioctl-omarchy` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | Driver starter kit with a USB microphone example | template (source only) |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | Sony driver and protocol library, including the WH-1000XM6 | AUR & `.deb`: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | Technics driver and protocol library, including the EAH-AZ100 | AUR & `.deb`: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | Razer driver and protocol library, including the Hammerhead V3 HyperSpeed | AUR & `.deb`: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | Soundcore driver and protocol library, including the VR P10 | AUR & `.deb`: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **Firmware Update Disclaimer**: Firmware flashing in vendor drivers is experimental and provided **at your own risk**. The authors and contributors accept no liability for bricked or damaged hardware — whenever possible, use the manufacturer's official companion app or updater for firmware upgrades.

## Contributing & Security

- **Authoring a driver or adding a model**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **Contribution rules & clean-room policy**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **Driver maturity & intake process**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **Security & firmware safety policy**: [`SECURITY.md`](../SECURITY.md)

## License

All repositories in the `open-audioctl` organization are licensed under **MITNC-1.1** ([`LicenseRef-MITNC-1.1`](../LICENSE)).
