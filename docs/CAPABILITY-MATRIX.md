# AHM Router Manager — Capability Matrix / ماتریس قابلیت‌ها

**AHMDEV · C-2026**

## Current implementation boundary / مرز پیاده‌سازی فعلی

The dashboard currently contains an in-memory simulator for three Irancell profiles only. It does not communicate with a physical router. All other device entries are catalog/documentation records. The API endpoints in this milestone expose read-only catalog metadata.

داشبورد فعلی فقط برای سه پروفایل ایرانسل شبیه‌ساز درون‌حافظه‌ای دارد و با مودم واقعی ارتباط برقرار نمی‌کند. سایر مدل‌ها صرفاً در کاتالوگ و مستندات ثبت شده‌اند. API این مرحله فقط فراداده کاتالوگ را به‌صورت خواندنی ارائه می‌کند.

## Status definitions / تعریف وضعیت‌ها

| Status | Meaning |
|---|---|
| `simulator` | Synthetic local behavior only; not hardware support |
| `planned` | Roadmap item; not implemented |
| `catalog-only` | Model guide/catalog record; no adapter |
| `implemented` | Code exists and has tests; does not automatically mean hardware verified |
| `verified` | Tested on the exact hardware and firmware version |

## Capability roadmap / نقشه راه قابلیت‌ها

The API `GET /api/capabilities` returns the canonical capability list and status. It currently tracks dashboard, WAN, cellular/SIM, Wi-Fi, guest Wi-Fi, LAN/DHCP, connected clients, firewall/NAT, port forwarding, VPN, QoS, mesh, IPv6, DNS/DoH, parental controls, diagnostics, firmware inventory/update, backup/restore, monitoring, logs, SMS, security hardening, multi-WAN, automation, and local API integrations.

این فهرست شامل داشبورد، WAN، سیم‌کارت و شبکه موبایل، Wi-Fi، شبکه مهمان، LAN/DHCP، دستگاه‌های متصل، فایروال/NAT، انتقال پورت، VPN، QoS، Mesh، IPv6، DNS امن، کنترل والدین، عیب‌یابی، Firmware، پشتیبان‌گیری، پایش، گزارش‌ها، پیامک، امن‌سازی، Multi-WAN، خودکارسازی و API محلی است. وضعیت هر قابلیت در API مشخص می‌شود؛ موارد برنامه‌ریزی‌شده هنوز پیاده‌سازی نشده‌اند.

## Safety requirements for real adapters / الزامات اتصال واقعی

1. Prefer documented vendor APIs (for example, authenticated OpenWrt interfaces) over browser scraping.
2. Start read-only; require explicit user-selected target and authenticated session.
3. Validate private-network targets and prevent arbitrary URL / SSRF access.
4. Never guess passwords, bypass login, or scan unrelated networks.
5. Protect secrets in memory, never log credentials, and use CSRF protection for writes.
6. Gate every write behind capability detection, confirmation, and audit logging.
7. Pin support to exact hardware revision and firmware; otherwise return unsupported/unknown.
8. Firmware updates and factory reset require extra warnings and explicit confirmation.

۱. اولویت با API رسمی و مستندشده سازنده است. ۲. اتصال از حالت فقط‌خواندنی شروع می‌شود. ۳. مقصد شبکه خصوصی باید اعتبارسنجی شود. ۴. حدس رمز، دورزدن ورود و اسکن شبکه‌های نامرتبط ممنوع است. ۵. رمزها نباید ثبت یا لاگ شوند. ۶. هر عملیات نوشتنی نیازمند تشخیص قابلیت، تأیید کاربر و گزارش ممیزی است. ۷. پشتیبانی باید به نسخه سخت‌افزاری و Firmware دقیق محدود باشد. ۸. به‌روزرسانی Firmware و بازنشانی کارخانه‌ای نیازمند هشدار و تأیید جداگانه است.

## Next engineering phases / مراحل بعدی

- Phase 1: catalog API, capability registry, searchable bilingual catalog (this commit).
- Phase 2: normalize adapter contract, model/firmware capability negotiation, safe read-only transport.
- Phase 3: implement and test vendor adapters one family at a time.
- Phase 4: add guarded write operations, credential/session handling, CSRF, audit log.
- Phase 5: diagnostics, monitoring, backup/restore, automation, export/import, packaging.

- مرحله ۱: API کاتالوگ، رجیستری قابلیت‌ها و فهرست جست‌وجوپذیر دوزبانه (این Commit).
- مرحله ۲: قرارداد یکپارچه آداپتور، تشخیص قابلیت بر اساس مدل و Firmware و ارتباط امن فقط‌خواندنی.
- مرحله ۳: پیاده‌سازی و آزمایش آداپتورهای سازندگان به‌صورت مرحله‌ای.
- مرحله ۴: عملیات نوشتنی محافظت‌شده، مدیریت نشست و رمز، CSRF و گزارش ممیزی.
- مرحله ۵: عیب‌یابی، پایش، پشتیبان‌گیری، خودکارسازی، خروجی/ورودی و بسته‌بندی.
