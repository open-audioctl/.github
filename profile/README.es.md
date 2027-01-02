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
  <strong>Una interfaz de audio en Linux para dispositivos de varias marcas</strong><br>
  Auriculares · Auriculares TWS · Auriculares para juegos · Micrófonos USB · Interfaces de audio
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## ¿Por qué open-audioctl?

open-audioctl usa protocolos obtenidos mediante ingeniería inversa para controlar auriculares, auriculares TWS, micrófonos USB e interfaces de audio compatibles sin aplicaciones propietarias ni APK de Android. El mismo widget de Plasma y la misma CLI funcionan con varias marcas.

Instala solo los controladores necesarios. Cada uno se ejecuta en un proceso separado, de modo que sus fallos se aíslan del resto del sistema. Las bibliotecas de protocolos pueden reutilizarse en otros proyectos.

## Arquitectura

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

## Vista previa del cliente Plasma 6

| Dispositivos y mezclador | Ecualizador personalizable de 10 bandas | Ajustes y firmware |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="Vista general de dispositivos" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="Ecualizador" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="Firmware y ajustes" width="260"> |

## Instalación rápida (Arch Linux / AUR)

Instala el demonio con la CLI, el widget de KDE Plasma 6 y solo los controladores de tus dispositivos:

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

Después, añade **Sonido y dispositivos de audio** al panel o a la bandeja del sistema de KDE Plasma, o ejecuta `open-audioctl list`.

## Repositorios

| Repositorio | Función | Paquetes / crates |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | Controlador del micrófono FIFINE AM8 y de la iluminación BM66PRO | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | Especificación común y herramientas de verificación de controladores | `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | Bibliotecas comunes de controladores y adaptadores para Linux | `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | Demonio de sesión de Linux y CLI | AUR: `open-audioctl` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | Widget de audio de KDE Plasma 6 | AUR: `open-audioctl-plasma` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | Plantilla de controlador con un ejemplo de micrófono USB | `open-audioctl-example`, `open-audioctl-driver-example` |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | Controlador Sony y biblioteca de protocolo, con soporte para WH-1000XM6 | AUR: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | Controlador Technics y biblioteca de protocolo, con soporte para EAH-AZ100 | AUR: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | Controlador Razer y biblioteca de protocolo, con soporte para Hammerhead V3 HyperSpeed | AUR: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | Controlador Soundcore y biblioteca de protocolo, con soporte para VR P10 | AUR: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **Aviso sobre la actualización de firmware**. La escritura de firmware mediante los controladores de cada marca es experimental y se hace **bajo tu responsabilidad**. Los autores y contributors no se hacen responsables de daños ni de dispositivos inutilizados. Siempre que sea posible, usa la aplicación o herramienta de actualización oficial del fabricante.

## Colaboración y seguridad

- **Creación de un controlador o incorporación de un modelo**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **Reglas de colaboración y política de desarrollo independiente (clean room)**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **Madurez de los controladores y proceso de admisión**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **Política de seguridad y de actualización segura del firmware**: [`SECURITY.md`](../SECURITY.md)

## Licencia

Todos los repositorios de la organización `open-audioctl` se distribuyen bajo la licencia **MITNC-1.1** ([`LicenseRef-MITNC-1.1`](../LICENSE)).
