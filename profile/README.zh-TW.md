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
  <strong>適用於多品牌裝置的統一 Linux 音訊介面</strong><br>
  耳機 · 真無線耳機 · 電競耳麥 · USB 麥克風 · 音訊介面
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## 為何使用 open-audioctl？

open-audioctl 透過逆向工程取得的通訊協定控制支援的耳機、真無線耳機、USB 麥克風及音訊介面，無須廠商專有應用程式或 Android APK。同一個 Plasma 小工具和 CLI 支援多個品牌。

只需安裝所需的驅動程式。每個驅動程式都在獨立的處理程序中執行，故障與系統其餘部分隔離。通訊協定程式庫也可用於其他專案。

## 架構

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

## Plasma 6 用戶端預覽

| 裝置概覽與混音器 | 10 頻段自訂等化器 | 設定與韌體 |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="裝置概覽" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="等化器" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="韌體與設定" width="260"> |

## 快速安裝（Arch Linux / AUR）

安裝背景服務與 CLI、KDE Plasma 6 小工具，以及手邊硬體所需的廠商驅動程式：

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

接著將 **音效與音訊裝置** 加到 KDE Plasma 面板或系統匣，或執行 `open-audioctl list`。

## 儲存庫

| 儲存庫 | 用途 | 套件 / Crate |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | FIFINE AM8 麥克風與 BM66PRO 燈光驅動 | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | 共用規格和驅動程式驗證工具 | `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | 共用驅動程式庫和 Linux 轉接層 | `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | Linux 工作階段背景服務與 CLI | AUR: `open-audioctl` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | KDE Plasma 6 音訊小工具 | AUR: `open-audioctl-plasma` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | 驅動程式開發範本，附 USB 麥克風範例 | `open-audioctl-example`, `open-audioctl-driver-example` |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | Sony 驅動程式與通訊協定程式庫，支援 WH-1000XM6 等裝置 | AUR: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | Technics 驅動程式與通訊協定程式庫，支援 EAH-AZ100 等裝置 | AUR: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | Razer 驅動程式與通訊協定程式庫，支援 Hammerhead V3 HyperSpeed 等裝置 | AUR: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | Soundcore 驅動程式與通訊協定程式庫，支援 VR P10 等裝置 | AUR: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **韌體更新免責聲明**：透過廠商驅動程式寫入韌體屬實驗性功能，**風險自負**。作者與 contributors 不對硬體損毀或無法使用承擔責任。請儘量使用製造商的官方配套應用程式或更新工具升級韌體。

## 貢獻與安全

- **撰寫驅動程式或新增型號**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **貢獻規則與淨室開發政策**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **驅動程式成熟度與納入流程**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **安全與韌體安全政策**: [`SECURITY.md`](../SECURITY.md)

## 授權條款

`open-audioctl` 組織的所有儲存庫均採用 **MITNC-1.1** 授權（[`LicenseRef-MITNC-1.1`](../LICENSE)）。
