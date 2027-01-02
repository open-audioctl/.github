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
  <strong>واجهة صوت موحّدة على Linux لأجهزة من علامات تجارية متعددة</strong><br>
  سماعات رأس · سماعات أذن لاسلكية بالكامل · سماعات ألعاب · ميكروفونات USB · واجهات صوتية
</p>

<p align="center">
  <a href="README.md">English</a> | <a href="README.ru.md">Русский</a> | <a href="README.zh-CN.md">简体中文</a> | <a href="README.zh-TW.md">繁體中文</a> | <a href="README.ja.md">日本語</a> | <a href="README.ko.md">한국어</a> | <a href="README.ar.md">العربية</a> | <a href="README.es.md">Español</a> | <a href="README.fr.md">Français</a> | <a href="README.de.md">Deutsch</a> | <a href="README.pt.md">Português</a> | <a href="README.it.md">Italiano</a> | <a href="README.tr.md">Türkçe</a> | <a href="README.pl.md">Polski</a> | <a href="README.uk.md">Українська</a>
</p>

---

## لماذا open-audioctl؟

يستخدم open-audioctl بروتوكولات حُلّلت بالهندسة العكسية للتحكم في سماعات الرأس وسماعات الأذن اللاسلكية بالكامل وميكروفونات USB والواجهات الصوتية المدعومة، من دون تطبيقات خاصة بالشركات المصنّعة أو ملفات Android APK. تعمل أداة Plasma وواجهة سطر الأوامر مع أجهزة من علامات متعددة.

ثبّت برامج التشغيل التي تحتاج إليها فقط. يعمل كل برنامج تشغيل في عملية منفصلة، ما يعزل أعطاله عن بقية النظام. يمكن إعادة استخدام مكتبات البروتوكولات في مشاريع أخرى.

## البنية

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

## معاينة عميل Plasma 6

| نظرة عامة على الأجهزة ومازج الصوت | معادل صوت قابل للتخصيص من 10 نطاقات | الإعدادات والبرامج الثابتة |
| :---: | :---: | :---: |
| <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/overview.png" alt="نظرة عامة على الأجهزة" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/equalizer.png" alt="معادل الصوت" width="260"> | <img src="https://raw.githubusercontent.com/open-audioctl/ui-plasma/main/docs/screenshots/firmware.png" alt="البرامج الثابتة والإعدادات" width="260"> |

## التثبيت السريع (Arch Linux / AUR)

ثبّت خدمة الخلفية وواجهة سطر الأوامر وأداة KDE Plasma 6، وبرامج التشغيل اللازمة لأجهزتك فقط:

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

ثم أضف **الصوت وأجهزة الصوت** إلى لوحة KDE Plasma أو صينية النظام، أو نفّذ `open-audioctl list`.

## المستودعات

| المستودع | الغرض | الحزم / حزم Rust |
|---|---|---|
| [`driver-fifine`](https://github.com/open-audioctl/driver-fifine) | برنامج تشغيل ميكروفون FIFINE AM8 وإضاءة BM66PRO | AUR & `.deb`: `open-audioctl-driver-fifine` |
| [`contract`](https://github.com/open-audioctl/contract) | مواصفات مشتركة وأدوات للتحقق من برامج التشغيل | `open-audioctl-contract`, `open-audioctl-transport`, `open-audioctl-conformance` |
| [`driver-common`](https://github.com/open-audioctl/driver-common) | مكتبات مشتركة لبرامج التشغيل ومحوّلات لـ Linux | `open-audioctl-driver-runtime`, `open-audioctl-transport-linux`, `open-audioctl-airoha` |
| [`daemon`](https://github.com/open-audioctl/daemon) | خدمة جلسة Linux وواجهة سطر أوامر | AUR: `open-audioctl` |
| [`ui-plasma`](https://github.com/open-audioctl/ui-plasma) | أداة صوت لـ KDE Plasma 6 | AUR: `open-audioctl-plasma` |
| [`driver-template`](https://github.com/open-audioctl/driver-template) | قالب لبرنامج تشغيل يتضمن مثالًا لميكروفون USB | `open-audioctl-example`, `open-audioctl-driver-example` |
| [`driver-sony`](https://github.com/open-audioctl/driver-sony) | برنامج تشغيل Sony ومكتبة بروتوكول يدعمان WH-1000XM6 | AUR: `open-audioctl-driver-sony` · crate: `open-audioctl-sony` |
| [`driver-technics`](https://github.com/open-audioctl/driver-technics) | برنامج تشغيل Technics ومكتبة بروتوكول يدعمان EAH-AZ100 | AUR: `open-audioctl-driver-technics` · crate: `open-audioctl-technics` |
| [`driver-razer`](https://github.com/open-audioctl/driver-razer) | برنامج تشغيل Razer ومكتبة بروتوكول يدعمان Hammerhead V3 HyperSpeed | AUR: `open-audioctl-driver-razer` · crate: `open-audioctl-razer` |
| [`driver-soundcore`](https://github.com/open-audioctl/driver-soundcore) | برنامج تشغيل Soundcore ومكتبة بروتوكول يدعمان VR P10 | AUR: `open-audioctl-driver-soundcore` · crate: `open-audioctl-soundcore` |

> [!WARNING]
> **إخلاء مسؤولية عن تحديث البرامج الثابتة**. كتابة البرامج الثابتة عبر برامج التشغيل المخصّصة لكل علامة ميزة تجريبية وتتم **على مسؤوليتك**. لا يتحمل المؤلفون وcontributors مسؤولية تلف الأجهزة أو تعطلها. استخدم تطبيق الشركة المصنّعة الرسمي أو أداة التحديث الرسمية كلما أمكن.

## المساهمة والأمان

- **إنشاء برنامج تشغيل أو إضافة طراز**: [`DRIVER_AUTHORING.md`](https://github.com/open-audioctl/contract/blob/main/docs/DRIVER_AUTHORING.md)
- **قواعد المساهمة وسياسة التطوير المستقل (clean room)**: [`CONTRIBUTING.md`](../CONTRIBUTING.md)
- **نضج برامج التشغيل وإجراءات قبولها**: [`GOVERNANCE.md`](https://github.com/open-audioctl/contract/blob/main/docs/GOVERNANCE.md)
- **سياسة الأمان وسلامة البرامج الثابتة**: [`SECURITY.md`](../SECURITY.md)

## الترخيص

جميع مستودعات مؤسسة `open-audioctl` مرخّصة بموجب **MITNC-1.1** ([`LicenseRef-MITNC-1.1`](../LICENSE)).
