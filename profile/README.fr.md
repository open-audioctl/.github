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
  <strong>Une interface audio Linux pour les appareils de plusieurs marques</strong><br>
  Casques · Écouteurs TWS · Casques de jeu · Microphones USB · Interfaces audio
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## Pourquoi open-audioctl ?

open-audioctl utilise des protocoles étudiés par rétro-ingénierie pour contrôler les casques, écouteurs TWS, microphones USB et interfaces audio compatibles sans application propriétaire ni APK Android. Le même plasmoïde et la même CLI fonctionnent avec plusieurs marques.

Installez uniquement les pilotes nécessaires. Chaque pilote s’exécute dans un processus distinct, ce qui isole ses défaillances du reste du système. Les bibliothèques de protocoles peuvent servir dans d’autres projets.

## Architecture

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

## Aperçu du client Plasma 6

| Appareils et mixeur | Égaliseur personnalisable à 10 bandes | Paramètres et micrologiciel |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="Aperçu des appareils" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="Égaliseur" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="Micrologiciel et paramètres" width="260"> |

## Installation rapide (Arch Linux / AUR)

Installez le démon et la CLI, le plasmoïde KDE Plasma 6 et les pilotes de vos appareils uniquement :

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

Ajoutez ensuite **Son et périphériques audio** au tableau de bord ou à la zone de notification de KDE Plasma, ou exécutez `open-audioctl list`.

## Dépôts

| Dépôt | Fonction | Paquets / crates |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | Pilote du microphone FIFINE AM8 et de l’éclairage BM66PRO | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | Spécification commune et outils de vérification des pilotes | `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | Bibliothèques communes de pilotes et adaptateurs Linux | `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | Démon de session Linux et CLI | AUR: `open-audioctl` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | Plasmoïde audio pour KDE Plasma 6 | AUR: `open-audioctl-plasma` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | Modèle de pilote avec un exemple de microphone USB | `open-audioctl-example`, `open-audioctl-driver-example` |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | Pilote Sony et bibliothèque de protocole, avec prise en charge du WH-1000XM6 | AUR: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | Pilote Technics et bibliothèque de protocole, avec prise en charge de l’EAH-AZ100 | AUR: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | Pilote Razer et bibliothèque de protocole, avec prise en charge du Hammerhead V3 HyperSpeed | AUR: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | Pilote Soundcore et bibliothèque de protocole, avec prise en charge du VR P10 | AUR: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **Avertissement sur la mise à jour du micrologiciel**. L’écriture du micrologiciel par les pilotes de chaque marque est expérimentale et s’effectue **à vos risques et périls**. Les auteurs et contributors déclinent toute responsabilité si un appareil est endommagé ou rendu inutilisable. Utilisez si possible l’application ou l’outil de mise à jour officiel du fabricant.

## Contribution et sécurité

- **Écriture d’un pilote ou ajout d’un modèle**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **Règles de contribution et politique de développement indépendant (clean room)**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **Maturité des pilotes et processus d’admission**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **Politique de sécurité du projet et des micrologiciels**: [`SECURITY.md`](../SECURITY.md)

## Licence

Tous les dépôts de l’organisation `open-audioctl` sont sous licence **MITNC-1.1** ([`LicenseRef-MITNC-1.1`](../LICENSE)).
