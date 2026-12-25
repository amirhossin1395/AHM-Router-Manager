# Capability Matrix / ماتریس قابلیت‌ها

**AHMDEV · C-2026**

## Current implementation boundary / محدوده فعلی

The catalog contains 33 model records across 11 brands. Every catalog model can now be opened in the generic local simulator. Three Irancell profiles retain their dedicated simulator identity; all other models use a **generic simulator profile**, not a device-specific firmware implementation. The simulator never contacts a physical router and never proves compatibility.

کاتالوگ فعلی شامل ۳۳ مدل از ۱۱ برند است. اکنون همه مدل‌های ثبت‌شده در شبیه‌ساز محلی باز می‌شوند. سه مدل ایرانسل پروفایل شبیه‌ساز اختصاصی خود را حفظ کرده‌اند؛ بقیه از پروفایل **شبیه‌ساز عمومی** استفاده می‌کنند، نه پیاده‌سازی اختصاصی Firmware. شبیه‌ساز هیچ ارتباطی با مودم واقعی برقرار نمی‌کند و سازگاری سخت‌افزاری را اثبات نمی‌کند.

## Implemented simulator sections / بخش‌های پیاده‌سازی‌شده در شبیه‌ساز

- Overview and synthetic telemetry / نمای کلی و داده‌های ساختگی
- Wi-Fi, guest Wi-Fi and LAN/DHCP / وای‌فای، شبکه مهمان و LAN/DHCP
- WAN/APN/DNS fields / فیلدهای WAN و APN و DNS
- Connected-client list, rename/block actions / فهرست دستگاه‌ها، تغییر نام و مسدودسازی
- Firewall, UPnP, DMZ and MAC-filter settings / فایروال، UPnP، DMZ و فیلتر MAC
- Parental-control domain list / فهرست دامنه‌های کنترل والدین
- Port forwarding / انتقال پورت
- Synthetic SMS inbox / صندوق پیامک ساختگی
- System settings, simulated reboot/reset / تنظیمات سیستم و راه‌اندازی مجدد/بازنشانی آزمایشی
- QoS configuration fields / فیلدهای تنظیم QoS
- VPN client/server configuration placeholders / فیلدهای اولیه VPN
- IPv6 configuration placeholders / فیلدهای اولیه IPv6
- DNS mode, encrypted DNS and filtering flags / حالت DNS، DNS رمزگذاری‌شده و فیلتر
- Mesh role and state placeholders / نقش و وضعیت اولیه Mesh
- Synthetic diagnostics / عیب‌یابی ساختگی
- Security review checklist simulation / شبیه‌سازی بررسی امنیت
- Automation schedule fields / فیلدهای زمان‌بندی خودکار
- Monitoring and retention settings / تنظیمات پایش و نگهداری
- In-memory simulator snapshot / نسخه پشتیبان داخل حافظه شبیه‌ساز
- Event log / گزارش رویداد

**Important:** fields and simulated actions above are not equivalent to functioning VPN tunnels, live ping/traceroute, real QoS, mesh pairing, live monitoring, actual firmware flashing, or physical backup/restore. Those require vendor-specific adapters and hardware tests.

**مهم:** فیلدها و عملیات شبیه‌سازی‌شده به معنی ایجاد تونل VPN، Ping/Traceroute واقعی، QoS واقعی، اتصال Mesh، پایش زنده، نصب Firmware یا پشتیبان‌گیری فیزیکی نیستند. این قابلیت‌ها به آداپتور اختصاصی سازنده و آزمایش روی دستگاه واقعی نیاز دارند.

## Status definitions / تعریف وضعیت‌ها

| Status | Meaning |
|---|---|
| `catalog-only` | Model and guide record |
| `simulated-generic` | Generic synthetic profile, not hardware support |
| `simulated-dedicated` | Dedicated synthetic model profile, not hardware support |
| `implemented` | Adapter code exists and is tested |
| `verified` | Tested on exact hardware revision and firmware |

## Real adapter requirements / الزامات آداپتور واقعی

1. Use documented vendor APIs or supported protocols; do not scrape login pages as the default.
2. Begin read-only and require explicit target selection and authenticated session.
3. Validate private-network targets and block arbitrary URLs / SSRF.
4. Never guess passwords, bypass login, or scan unrelated networks.
5. Never log credentials, tokens, Wi-Fi keys, serial numbers, or IMEI.
6. Gate every write behind capability detection, confirmation, and audit logging.
7. Pin compatibility to exact hardware revision and firmware; otherwise return unknown/unsupported.
8. Firmware updates, reboot and factory reset require extra warnings and explicit confirmation.
9. Add adapter tests with recorded, sanitized fixtures before connecting physical devices.
10. Do not mark a model verified without repeatable physical test evidence.

۱. از API رسمی یا پروتکل پشتیبانی‌شده استفاده شود. ۲. اتصال ابتدا فقط‌خواندنی باشد. ۳. مقصد خصوصی اعتبارسنجی و درخواست‌های SSRF مسدود شوند. ۴. حدس رمز یا دورزدن ورود انجام نشود. ۵. رمز، توکن، کلید Wi-Fi، سریال و IMEI در گزارش ثبت نشوند. ۶. هر تغییر نیازمند تشخیص قابلیت، تأیید و ثبت رویداد باشد. ۷. سازگاری به Revision و Firmware دقیق محدود شود. ۸. به‌روزرسانی Firmware، راه‌اندازی مجدد و بازنشانی کارخانه‌ای هشدار و تأیید جداگانه داشته باشند. ۹. پیش از اتصال واقعی، تست آداپتور با داده‌های نمونه پاک‌سازی‌شده نوشته شود. ۱۰. بدون شواهد تست تکرارپذیر، مدل تأییدشده اعلام نشود.

## Remaining roadmap / ادامه مسیر

- Vendor-specific read-only adapters for ASUS, Nokia, TP-Link, Huawei, ZTE, D-Link, MikroTik, Apple, Samsung and carrier gateways.
- Auth/session management, CSRF, secure credential storage and role-based permissions.
- Real diagnostics, monitoring, QoS, VPN, IPv6, mesh and firmware inventory where supported by the exact device.
- Signed firmware validation, staged upgrade and recovery plan.
- Encrypted backup export/import with secrets excluded by default.
- Cross-platform packaging and installation.

- آداپتورهای فقط‌خواندنی اختصاصی برای برندها و مودم‌های اپراتوری.
- مدیریت نشست، CSRF، نگهداری امن اعتبارنامه و سطح دسترسی.
- عیب‌یابی، پایش، QoS، VPN، IPv6، Mesh و اطلاعات Firmware واقعی در مدل‌های پشتیبانی‌شده.
- اعتبارسنجی امضای Firmware و برنامه بازیابی.
- خروجی/ورودی پشتیبان رمزگذاری‌شده با حذف پیش‌فرض رمزها.
- بسته‌بندی و نصب چندسکویی.
