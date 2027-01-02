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
  <strong>Uma interface de áudio no Linux para dispositivos de várias marcas</strong><br>
  Fones de ouvido · Fones TWS · Headsets para jogos · Microfones USB · Interfaces de áudio
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## Por que usar open-audioctl?

open-audioctl usa protocolos analisados por engenharia reversa para controlar fones de ouvido, fones TWS, microfones USB e interfaces de áudio compatíveis, sem aplicativos proprietários nem APKs do Android. O mesmo widget do Plasma e a mesma CLI funcionam com várias marcas.

Instale apenas os drivers necessários. Cada driver é executado em um processo separado, isolando falhas do restante do sistema. As bibliotecas de protocolos podem ser reutilizadas em outros projetos.

## Arquitetura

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

## Prévia do cliente para Plasma 6

| Visão geral dos dispositivos e mixer | Equalizador personalizável de 10 bandas | Configurações e firmware |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="Visão geral dos dispositivos" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="Equalizador" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="Firmware e configurações" width="260"> |

## Instalação rápida (Arch Linux / AUR)

Instale o daemon com a CLI, o widget do KDE Plasma 6 e apenas os drivers dos seus dispositivos:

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

Em seguida, adicione **Som e dispositivos de áudio** ao painel ou à bandeja do sistema do KDE Plasma, ou execute `open-audioctl list`.

## Repositórios

| Repositório | Finalidade | Pacotes / crates |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | Controlador do microfone FIFINE AM8 e da iluminação BM66PRO | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | Especificação comum e ferramentas de verificação de drivers | `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | Bibliotecas compartilhadas de drivers e adaptadores para Linux | `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | Daemon de sessão do Linux e CLI | AUR: `open-audioctl` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | Widget de áudio para KDE Plasma 6 | AUR: `open-audioctl-plasma` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | Modelo de driver com exemplo para microfone USB | `open-audioctl-example`, `open-audioctl-driver-example` |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | Driver Sony e biblioteca de protocolo, com suporte ao WH-1000XM6 | AUR: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | Driver Technics e biblioteca de protocolo, com suporte ao EAH-AZ100 | AUR: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | Driver Razer e biblioteca de protocolo, com suporte ao Hammerhead V3 HyperSpeed | AUR: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | Driver Soundcore e biblioteca de protocolo, com suporte ao VR P10 | AUR: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **Aviso sobre atualização de firmware**. A gravação de firmware pelos drivers de cada marca é experimental e feita **por sua conta e risco**. Os autores e contributors não se responsabilizam por equipamentos danificados ou inutilizados. Sempre que possível, use o aplicativo ou a ferramenta de atualização oficial do fabricante.

## Contribuição e segurança

- **Criação de um driver ou inclusão de um modelo**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **Regras de contribuição e política de desenvolvimento independente (clean room)**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **Maturidade dos drivers e processo de admissão**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **Política de segurança do projeto e de firmware**: [`SECURITY.md`](../SECURITY.md)

## Licença

Todos os repositórios da organização `open-audioctl` são licenciados sob a **MITNC-1.1** ([`LicenseRef-MITNC-1.1`](../LICENSE)).
