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
  <strong>Единый аудиоинтерфейс Linux для устройств разных производителей</strong><br>
  Наушники · TWS-наушники · Игровые гарнитуры · USB-микрофоны · Аудиоинтерфейсы
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## Зачем нужен open-audioctl?

open-audioctl управляет поддерживаемыми наушниками, TWS-наушниками, USB-микрофонами и аудиоинтерфейсами через протоколы, изученные методом обратной разработки. Фирменные приложения и Android APK не требуются. Виджет Plasma и CLI работают с устройствами разных производителей.

Устанавливайте только нужные драйверы. Каждый работает в отдельном процессе, поэтому его сбой изолирован. Библиотеки протоколов можно использовать в других проектах.

## Архитектура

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

## Клиент для Plasma 6

| Устройства и микшер | Настраиваемый 10-полосный эквалайзер | Настройки и прошивка |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="Обзор устройств" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="Эквалайзер" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="Прошивка и настройки" width="260"> |

## Быстрая установка (Arch Linux / AUR)

Установите демон с CLI, виджет KDE Plasma 6 и драйверы для своих устройств:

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

Затем добавьте **Звук и аудиоустройства** на панель или в системный лоток KDE Plasma либо выполните `open-audioctl list`.

## Репозитории

| Репозиторий | Назначение | Пакеты / крейты |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | Драйвер микрофона FIFINE AM8 и подсветки BM66PRO | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | Общая спецификация и инструменты проверки драйверов | `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | Общие библиотеки драйверов и адаптеры Linux | `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | Демон пользовательского сеанса Linux и CLI | AUR: `open-audioctl` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | Аудиовиджет KDE Plasma 6 | AUR: `open-audioctl-plasma` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | Шаблон драйвера с примером для USB-микрофона | `open-audioctl-example`, `open-audioctl-driver-example` |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | Драйвер Sony и библиотека протокола, включая поддержку WH-1000XM6 | AUR: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | Драйвер Technics и библиотека протокола, включая поддержку EAH-AZ100 | AUR: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | Драйвер Razer и библиотека протокола, включая поддержку Hammerhead V3 HyperSpeed | AUR: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | Драйвер Soundcore и библиотека протокола, включая поддержку VR P10 | AUR: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **Обновление прошивки**. Прошивка через драйверы производителей экспериментальна и выполняется **на ваш риск**. Авторы и contributors не несут ответственности за повреждение или выход оборудования из строя. По возможности обновляйте прошивку через официальное приложение или утилиту производителя.

## Участие в проекте и безопасность

- **Написание драйвера или добавление модели**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **Правила участия и политика независимой разработки (clean room)**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **Зрелость драйверов и порядок их приёма**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **Политика безопасности и безопасной работы с прошивками**: [`SECURITY.md`](../SECURITY.md)

## Лицензия

Все репозитории организации `open-audioctl` распространяются по лицензии **MITNC-1.1** ([`LicenseRef-MITNC-1.1`](../LICENSE)).
