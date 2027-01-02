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
  <strong>Farklı markaların cihazları için tek bir Linux ses arayüzü</strong><br>
  Kulaklıklar · TWS kulaklıklar · Oyuncu kulaklıkları · USB mikrofonlar · Ses arayüzleri
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## Neden open-audioctl?

open-audioctl, tersine mühendislikle çözümlenen protokolleri kullanarak desteklenen kulaklıkları, TWS kulaklıkları, USB mikrofonları ve ses arayüzlerini yönetir. Üreticinin kapalı kaynak uygulamaları veya Android APK dosyaları gerekmez. Aynı Plasma gereci ve CLI farklı markalarla çalışır.

Yalnızca gerekli sürücüleri kurun. Her sürücü ayrı bir süreçte çalışır ve hatası sistemin geri kalanından yalıtılır. Protokol kitaplıkları başka projelerde de kullanılabilir.

## Mimari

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

## Plasma 6 istemci önizlemesi

| Cihazlar ve ses mikseri | Ayarlanabilir 10 bantlı ekolayzır | Ayarlar ve aygıt yazılımı |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="Cihazlara genel bakış" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="Ekolayzır" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="Aygıt yazılımı ve ayarlar" width="260"> |

## Hızlı kurulum (Arch Linux / AUR)

Arka plan hizmetini ve CLI’yi, KDE Plasma 6 gerecini ve yalnızca kendi donanımınızın sürücülerini kurun:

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

Ardından KDE Plasma paneline veya sistem tepsisine **Ses ve Ses Aygıtları** gerecini ekleyin ya da `open-audioctl list` komutunu çalıştırın.

## Depolar

| Depo | Amaç | Paketler / Crate’ler |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | FIFINE AM8 mikrofon ve BM66PRO aydınlatma sürücüsü | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | Ortak belirtim ve sürücü doğrulama araçları | `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | Ortak sürücü kitaplıkları ve Linux bağdaştırıcıları | `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | Linux oturum hizmeti ve CLI | AUR: `open-audioctl` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | KDE Plasma 6 ses gereci | AUR: `open-audioctl-plasma` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | USB mikrofon örneği içeren sürücü şablonu | `open-audioctl-example`, `open-audioctl-driver-example` |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | WH-1000XM6 desteği dahil Sony sürücüsü ve protokol kitaplığı | AUR: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | EAH-AZ100 desteği dahil Technics sürücüsü ve protokol kitaplığı | AUR: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | Hammerhead V3 HyperSpeed desteği dahil Razer sürücüsü ve protokol kitaplığı | AUR: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | VR P10 desteği dahil Soundcore sürücüsü ve protokol kitaplığı | AUR: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **Aygıt yazılımı güncelleme uyarısı**. Üretici sürücüleriyle aygıt yazılımı yükleme deneyseldir ve **riski size aittir**. Yazarlar ve contributors, hasar gören veya kullanılamaz duruma gelen donanımdan sorumlu değildir. Mümkünse üreticinin resmî uygulamasını veya güncelleme aracını kullanın.

## Katkı ve güvenlik

- **Sürücü yazma veya model ekleme**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **Katkı kuralları ve bağımsız geliştirme (clean room) politikası**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **Sürücü olgunluğu ve kabul süreci**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **Güvenlik ve aygıt yazılımı güvenliği politikası**: [`SECURITY.md`](../SECURITY.md)

## Lisans

`open-audioctl` kuruluşunun tüm depoları **MITNC-1.1** ([`LicenseRef-MITNC-1.1`](../LICENSE)) lisansıyla sunulur.
