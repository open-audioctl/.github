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
  <strong>여러 브랜드의 기기를 위한 통합 Linux 오디오 인터페이스</strong><br>
  헤드폰 · 완전 무선 이어버드 · 게이밍 헤드셋 · USB 마이크 · 오디오 인터페이스
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## open-audioctl의 용도

open-audioctl은 역공학으로 분석한 프로토콜로 지원되는 헤드폰, 완전 무선 이어버드, USB 마이크, 오디오 인터페이스를 제어합니다. 제조사 전용 앱이나 Android APK가 필요하지 않습니다. 동일한 Plasma 위젯과 CLI로 여러 브랜드의 기기를 제어할 수 있습니다.

필요한 드라이버만 설치합니다. 각 드라이버는 별도 프로세스에서 실행되므로 장애가 시스템의 다른 부분에 영향을 주지 않습니다. 프로토콜 라이브러리는 다른 프로젝트에서도 재사용할 수 있습니다.

## 아키텍처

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

## Plasma 6 클라이언트 미리보기

| 기기 개요 및 믹서 | 사용자 설정 10밴드 이퀄라이저 | 설정 및 펌웨어 |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="기기 개요" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="이퀄라이저" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="펌웨어 및 설정" width="260"> |

## 빠른 설치(Arch Linux / AUR)

데몬과 CLI, KDE Plasma 6 위젯, 보유한 기기에 필요한 제조사 드라이버를 설치합니다.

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

그런 다음 KDE Plasma 패널 또는 시스템 트레이에 **소리 및 오디오 장치**를 추가하거나 `open-audioctl list`를 실행합니다.

## 저장소

| 저장소 | 용도 | 패키지 / 크레이트 |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | FIFINE AM8 마이크 및 BM66PRO 조명 드라이버 | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | 공통 사양 및 드라이버 검증 도구 | `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | 공통 드라이버 라이브러리 및 Linux 어댑터 | `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | Linux 세션 데몬 및 CLI | AUR: `open-audioctl` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | KDE Plasma 6 오디오 위젯 | AUR: `open-audioctl-plasma` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | USB 마이크 예제가 포함된 드라이버 템플릿 | `open-audioctl-example`, `open-audioctl-driver-example` |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | WH-1000XM6 등을 지원하는 Sony 드라이버 및 프로토콜 라이브러리 | AUR: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | EAH-AZ100 등을 지원하는 Technics 드라이버 및 프로토콜 라이브러리 | AUR: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | Hammerhead V3 HyperSpeed 등을 지원하는 Razer 드라이버 및 프로토콜 라이브러리 | AUR: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | VR P10 등을 지원하는 Soundcore 드라이버 및 프로토콜 라이브러리 | AUR: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **펌웨어 업데이트 면책 조항**. 제조사별 드라이버를 통한 펌웨어 쓰기는 실험 기능이며 **사용자 본인의 책임**으로 수행합니다. 작성자와 contributors는 기기 손상이나 작동 불능에 책임을 지지 않습니다. 가능하면 제조사의 공식 앱이나 업데이트 도구를 사용하세요.

## 기여 및 보안

- **드라이버 작성 또는 모델 추가**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **기여 규칙 및 클린룸 정책**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **드라이버 성숙도 및 채택 절차**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **보안 및 펌웨어 안전 정책**: [`SECURITY.md`](../SECURITY.md)

## 라이선스

`open-audioctl` 조직의 모든 저장소는 **MITNC-1.1** ([`LicenseRef-MITNC-1.1`](../LICENSE)) 라이선스로 제공됩니다.
