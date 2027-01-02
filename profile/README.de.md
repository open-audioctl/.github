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
  <strong>Eine Linux-Audiooberfläche für Geräte verschiedener Hersteller</strong><br>
  Kopfhörer · TWS-Ohrhörer · Gaming-Headsets · USB-Mikrofone · Audiointerfaces
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## Warum open-audioctl?

open-audioctl nutzt per Reverse Engineering analysierte Protokolle, um unterstützte Kopfhörer, TWS-Ohrhörer, USB-Mikrofone und Audiointerfaces ohne proprietäre Hersteller-Apps oder Android-APKs zu steuern. Dasselbe Plasma-Miniprogramm und dieselbe CLI funktionieren mit Geräten verschiedener Hersteller.

Installiere nur die benötigten Treiber. Jeder läuft in einem eigenen Prozess, sodass Ausfälle vom übrigen System isoliert bleiben. Die Protokollbibliotheken lassen sich in anderen Projekten wiederverwenden.

## Architektur

```mermaid
flowchart LR
    UI["KDE Plasma widget"] <-->|D-Bus| Daemon["open-audioctld"]
    CLI["open-audioctl CLI"] <-->|D-Bus| Daemon
    Daemon <--> Sony["Sony driver"]
    Daemon <--> Tech["Technics driver"]
    Daemon <--> Razer["Razer driver"]
    Daemon <--> Soundcore["Soundcore driver"]
    Daemon <--> Ext["Third-party drivers"]
```

## Vorschau des Clients für Plasma 6

| Geräteübersicht und Mixer | Anpassbarer 10-Band-Equalizer | Einstellungen und Firmware |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="Geräteübersicht" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="Equalizer" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="Firmware und Einstellungen" width="260"> |

## Schnellinstallation (Arch Linux / AUR)

Installiere den Daemon mit CLI, das Miniprogramm für KDE Plasma 6 und nur die Treiber für deine Geräte:

```bash
# Core daemon/CLI + Plasma 6 tray widget
yay -S open-audioctl open-audioctl-plasma

# Add any vendor drivers you need:
yay -S open-audioctl-driver-sony \
       open-audioctl-driver-technics \
       open-audioctl-driver-razer \
       open-audioctl-driver-soundcore

# Enable the user session daemon
systemctl --user enable --now open-audioctld.service
```

Füge anschließend **Klang und Audiogeräte** zur Kontrollleiste oder zum Systemabschnitt von KDE Plasma hinzu oder führe `open-audioctl list` aus.

## Repositorys

| Repository | Zweck | Pakete / Crates |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | Treiber für FIFINE-AM8-Mikrofon und BM66PRO-Beleuchtung | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | Gemeinsame Spezifikation und Werkzeuge zur Treiberprüfung | `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | Gemeinsame Treiberbibliotheken und Linux-Adapter | `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | Linux-Sitzungsdaemon und CLI | AUR: `open-audioctl` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | Audio-Miniprogramm für KDE Plasma 6 | AUR: `open-audioctl-plasma` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | Treibervorlage mit einem USB-Mikrofon als Beispiel | `open-audioctl-example`, `open-audioctl-driver-example` |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | Sony-Treiber und Protokollbibliothek mit Unterstützung für WH-1000XM6 | AUR: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | Technics-Treiber und Protokollbibliothek mit Unterstützung für EAH-AZ100 | AUR: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | Razer-Treiber und Protokollbibliothek mit Unterstützung für Hammerhead V3 HyperSpeed | AUR: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | Soundcore-Treiber und Protokollbibliothek mit Unterstützung für VR P10 | AUR: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **Haftungsausschluss für Firmware-Updates**. Das Flashen von Firmware über die herstellerspezifischen Treiber ist experimentell und erfolgt **auf eigenes Risiko**. Die Autoren und contributors haften nicht für beschädigte oder unbrauchbare Geräte. Verwende nach Möglichkeit die offizielle App oder das Update-Programm des Herstellers.

## Mitwirkung und Sicherheit

- **Treiber schreiben oder Modell hinzufügen**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **Regeln für Beiträge und Richtlinie zur unabhängigen Entwicklung (Clean Room)**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **Reifegrad und Aufnahmeverfahren für Treiber**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **Richtlinie zur Projekt- und Firmware-Sicherheit**: [`SECURITY.md`](../SECURITY.md)

## Lizenz

Alle Repositorys der Organisation `open-audioctl` stehen unter der Lizenz **MITNC-1.1** ([`LicenseRef-MITNC-1.1`](../LICENSE)).
