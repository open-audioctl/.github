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
  <strong>Єдиний аудіоінтерфейс Linux для пристроїв різних виробників</strong><br>
  Навушники · Навушники TWS · Ігрові гарнітури · USB-мікрофони · Аудіоінтерфейси
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## Навіщо потрібен open-audioctl?

open-audioctl керує підтримуваними навушниками, навушниками TWS, USB-мікрофонами й аудіоінтерфейсами за допомогою протоколів, вивчених шляхом зворотної розробки. Фірмові застосунки й Android APK не потрібні. Віджет Plasma та CLI працюють із пристроями різних виробників.

Встановлюйте лише потрібні драйвери. Кожен працює в окремому процесі, тому його збій ізольовано. Бібліотеки протоколів можна використовувати в інших проєктах.

## Архітектура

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

## Клієнт для Plasma 6

| Огляд пристроїв і мікшер | Налаштовуваний 10-смуговий еквалайзер | Налаштування й прошивка |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="Огляд пристроїв" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="Еквалайзер" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="Прошивка й налаштування" width="260"> |

## Швидке встановлення (Arch Linux / AUR)

Встановіть демон із CLI, віджет KDE Plasma 6 і драйвери для своїх пристроїв:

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

Потім додайте **Звук та аудіопристрої** до панелі чи системного лотка KDE Plasma або виконайте `open-audioctl list`.

## Репозиторії

| Репозиторій | Призначення | Пакунки / крейти |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | Драйвер мікрофона FIFINE AM8 і підсвітлення BM66PRO | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | Спільна специфікація та засоби перевірки драйверів | `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | Спільні бібліотеки драйверів та адаптери Linux | `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | Демон сеансу користувача Linux і CLI | AUR: `open-audioctl` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | Аудіовіджет KDE Plasma 6 | AUR: `open-audioctl-plasma` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | Шаблон драйвера з прикладом для USB-мікрофона | `open-audioctl-example`, `open-audioctl-driver-example` |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | Драйвер Sony та бібліотека протоколу з підтримкою WH-1000XM6 | AUR: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | Драйвер Technics та бібліотека протоколу з підтримкою EAH-AZ100 | AUR: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | Драйвер Razer та бібліотека протоколу з підтримкою Hammerhead V3 HyperSpeed | AUR: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | Драйвер Soundcore та бібліотека протоколу з підтримкою VR P10 | AUR: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **Оновлення прошивки**. Запис прошивки через драйвери виробників експериментальний і виконується **на ваш ризик**. Автори та contributors не відповідають за пошкодження чи вихід обладнання з ладу. За можливості оновлюйте прошивку через офіційний застосунок або утиліту виробника.

## Участь у проєкті й безпека

- **Створення драйвера або додавання моделі**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **Правила участі та політика незалежної розробки (clean room)**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **Зрілість драйверів і порядок прийняття**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **Політика безпеки та безпечної роботи з прошивками**: [`SECURITY.md`](../SECURITY.md)

## Ліцензія

Усі репозиторії організації `open-audioctl` поширюються за ліцензією **MITNC-1.1** ([`LicenseRef-MITNC-1.1`](../LICENSE)).
