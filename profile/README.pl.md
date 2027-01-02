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
  <strong>Jeden interfejs audio w Linuksie dla urządzeń różnych marek</strong><br>
  Słuchawki · Słuchawki TWS · Zestawy słuchawkowe dla graczy · Mikrofony USB · Interfejsy audio
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## Do czego służy open-audioctl?

open-audioctl używa protokołów odtworzonych metodą inżynierii wstecznej do obsługi zgodnych słuchawek, słuchawek TWS, mikrofonów USB i interfejsów audio. Nie wymaga firmowych aplikacji ani plików APK dla Androida. Ten sam widżet Plasma i CLI obsługują różne marki.

Zainstaluj tylko potrzebne sterowniki. Każdy działa w osobnym procesie, co izoluje jego awarie od reszty systemu. Biblioteki protokołów można wykorzystać w innych projektach.

## Architektura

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

## Podgląd klienta Plasma 6

| Przegląd urządzeń i mikser | Konfigurowalny korektor 10-pasmowy | Ustawienia i oprogramowanie sprzętowe |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="Przegląd urządzeń" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="Korektor" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="Oprogramowanie sprzętowe i ustawienia" width="260"> |

## Szybka instalacja (Arch Linux / AUR)

Zainstaluj demona z CLI, widżet KDE Plasma 6 oraz sterowniki do posiadanych urządzeń:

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

Następnie dodaj **Dźwięk i urządzenia audio** do panelu lub zasobnika systemowego KDE Plasma albo uruchom `open-audioctl list`.

## Repozytoria

| Repozytorium | Przeznaczenie | Pakiety / pakiety Rust |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | Sterownik mikrofonu FIFINE AM8 i oświetlenia BM66PRO | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | Wspólna specyfikacja i narzędzia do weryfikacji sterowników | `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | Wspólne biblioteki sterowników i adaptery dla Linuksa | `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | Demon sesji Linuksa i CLI | AUR: `open-audioctl` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | Widżet audio KDE Plasma 6 | AUR: `open-audioctl-plasma` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | Szablon sterownika z przykładem dla mikrofonu USB | `open-audioctl-example`, `open-audioctl-driver-example` |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | Sterownik Sony i biblioteka protokołu, w tym obsługa WH-1000XM6 | AUR: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | Sterownik Technics i biblioteka protokołu, w tym obsługa EAH-AZ100 | AUR: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | Sterownik Razer i biblioteka protokołu, w tym obsługa Hammerhead V3 HyperSpeed | AUR: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | Sterownik Soundcore i biblioteka protokołu, w tym obsługa VR P10 | AUR: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **Aktualizacja oprogramowania sprzętowego**. Wgrywanie oprogramowania sprzętowego przez sterowniki producentów jest eksperymentalne i odbywa się **na własne ryzyko**. Autorzy i contributors nie odpowiadają za uszkodzony lub unieruchomiony sprzęt. W miarę możliwości używaj oficjalnej aplikacji lub narzędzia aktualizacji producenta.

## Współtworzenie i bezpieczeństwo

- **Tworzenie sterownika lub dodawanie modelu**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **Zasady współtworzenia i niezależnej implementacji (clean room)**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **Dojrzałość sterowników i procedura przyjmowania**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **Zasady bezpieczeństwa systemu i oprogramowania sprzętowego**: [`SECURITY.md`](../SECURITY.md)

## Licencja

Wszystkie repozytoria organizacji `open-audioctl` są udostępniane na licencji **MITNC-1.1** ([`LicenseRef-MITNC-1.1`](../LICENSE)).
