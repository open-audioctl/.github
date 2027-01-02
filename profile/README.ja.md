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
  <strong>複数メーカーの機器に対応する Linux 共通のオーディオインターフェース</strong><br>
  ヘッドホン · 完全ワイヤレスイヤホン · ゲーミングヘッドセット · USB マイク · オーディオインターフェース
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## open-audioctl の特長

open-audioctl はリバースエンジニアリングで解析したプロトコルを使い、対応するヘッドホン、完全ワイヤレスイヤホン、USB マイク、オーディオインターフェースを操作します。メーカー独自のアプリや Android APK は不要です。同じ Plasma ウィジェットと CLI で複数メーカーの機器を操作できます。

必要なドライバーだけをインストールします。各ドライバーは独立したプロセスで動作するため、障害はシステムの他の部分に波及しません。プロトコルライブラリは他のプロジェクトでも再利用できます。

## アーキテクチャ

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

## Plasma 6 クライアントのプレビュー

| デバイス一覧とミキサー | カスタム 10 バンドイコライザー | 設定とファームウェア |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="デバイス一覧" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="イコライザー" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="ファームウェアと設定" width="260"> |

## クイックインストール（Arch Linux / AUR）

デーモンと CLI、KDE Plasma 6 ウィジェット、お使いの機器に必要なドライバーをインストールします。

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

次に **サウンドとオーディオデバイス** を KDE Plasma のパネルまたはシステムトレイに追加するか、`open-audioctl list` を実行します。

## リポジトリ

| リポジトリ | 用途 | パッケージ / クレート |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | FIFINE AM8 マイクと BM66PRO ライティング用ドライバー | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | 共通仕様とドライバー検証ツール | `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | 共通ドライバーライブラリと Linux アダプター | `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | Linux セッションデーモンと CLI | AUR: `open-audioctl` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | KDE Plasma 6 オーディオウィジェット | AUR: `open-audioctl-plasma` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | USB マイクの実装例付きドライバー開発テンプレート | `open-audioctl-example`, `open-audioctl-driver-example` |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | Sony ドライバーとプロトコルライブラリ（WH-1000XM6 などに対応） | AUR: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | Technics ドライバーとプロトコルライブラリ（EAH-AZ100 などに対応） | AUR: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | Razer ドライバーとプロトコルライブラリ（Hammerhead V3 HyperSpeed などに対応） | AUR: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | Soundcore ドライバーとプロトコルライブラリ（VR P10 などに対応） | AUR: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **ファームウェア更新の免責事項**。各社向けドライバーによるファームウェア書き込みは実験的機能です。**自己責任**で使用してください。作者および contributors は、機器の破損や動作不能について責任を負いません。可能な限りメーカー公式のアプリや更新ツールを使用してください。

## 貢献とセキュリティ

- **ドライバーの作成・機種の追加**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **貢献ルールとクリーンルーム開発方針**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **ドライバーの成熟度と受け入れ手順**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **セキュリティとファームウェアの安全方針**: [`SECURITY.md`](../SECURITY.md)

## ライセンス

`open-audioctl` 組織の全リポジトリは **MITNC-1.1**（[`LicenseRef-MITNC-1.1`](../LICENSE)）で提供されます。
