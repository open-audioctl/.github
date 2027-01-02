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
  <strong>Un’unica interfaccia audio Linux per dispositivi di più marchi</strong><br>
  Cuffie · Auricolari TWS · Cuffie da gioco · Microfoni USB · Interfacce audio
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## Perché open-audioctl?

open-audioctl usa protocolli analizzati tramite reverse engineering per gestire cuffie, auricolari TWS, microfoni USB e interfacce audio compatibili senza app proprietarie o APK Android. Lo stesso widget di Plasma e la stessa CLI funzionano con più marchi.

Installa solo i driver necessari. Ogni driver viene eseguito in un processo separato, isolando eventuali guasti dal resto del sistema. Le librerie dei protocolli possono essere riutilizzate in altri progetti.

## Architettura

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

## Anteprima del client per Plasma 6

| Dispositivi e mixer | Equalizzatore personalizzabile a 10 bande | Impostazioni e firmware |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="Panoramica dei dispositivi" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="Equalizzatore" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="Firmware e impostazioni" width="260"> |

## Installazione rapida (Arch Linux / AUR)

Installa il demone con la CLI, il widget di KDE Plasma 6 e solo i driver per i tuoi dispositivi:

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

Aggiungi poi **Audio e dispositivi audio** al pannello o al vassoio di sistema di KDE Plasma, oppure esegui `open-audioctl list`.

## Repository

| Repository | Scopo | Pacchetti / crate |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | Driver per microfono FIFINE AM8 e illuminazione BM66PRO | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | Specifica comune e strumenti di verifica dei driver | `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | Librerie condivise per i driver e adattatori Linux | `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | Demone di sessione Linux e CLI | AUR: `open-audioctl` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | Widget audio di KDE Plasma 6 | AUR: `open-audioctl-plasma` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | Modello di driver con esempio per microfono USB | `open-audioctl-example`, `open-audioctl-driver-example` |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | Driver Sony e libreria di protocollo, con supporto per WH-1000XM6 | AUR: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | Driver Technics e libreria di protocollo, con supporto per EAH-AZ100 | AUR: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | Driver Razer e libreria di protocollo, con supporto per Hammerhead V3 HyperSpeed | AUR: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | Driver Soundcore e libreria di protocollo, con supporto per VR P10 | AUR: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **Avvertenza sugli aggiornamenti del firmware**. La scrittura del firmware tramite i driver dei singoli marchi è sperimentale e avviene **a proprio rischio**. Gli autori e contributors declinano ogni responsabilità per dispositivi danneggiati o resi inutilizzabili. Quando possibile, usa l’app o lo strumento di aggiornamento ufficiale del produttore.

## Contributi e sicurezza

- **Scrittura di un driver o aggiunta di un modello**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **Regole di contribuzione e politica di sviluppo indipendente (clean room)**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **Maturità dei driver e procedura di ammissione**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **Politica di sicurezza del progetto e del firmware**: [`SECURITY.md`](../SECURITY.md)

## Licenza

Tutti i repository dell’organizzazione `open-audioctl` sono distribuiti con licenza **MITNC-1.1** ([`LicenseRef-MITNC-1.1`](../LICENSE)).
