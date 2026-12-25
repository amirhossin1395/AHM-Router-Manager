# AHM Router Manager

**Professional local-first router management workspace** · **AHMDEV** · **C-2026**

AHM Router Manager is an open-source, bilingual (Persian/English) workspace for a unified router-management experience. It includes a searchable catalog, model guides, a capability matrix, a multi-model local simulator, and an extensible adapter architecture.

> **Compatibility truth:** the catalog currently lists 33 model records across 11 brands. Three Irancell profiles have dedicated simulator profiles. Every other listed model can be opened in a generic simulator profile. None of these simulator profiles proves hardware compatibility or contacts a physical router.

## فارسی | معرفی
AHM Router Manager یک پروژه متن‌باز و دوزبانه برای مدیریت یکپارچه مودم و روتر است. امکانات پروژه شامل کاتالوگ مدل‌ها، راهنمای اختصاصی مدل‌ها، ماتریس قابلیت‌ها، شبیه‌ساز چندمدلی و معماری قابل توسعه برای آداپتورهای واقعی است.

**وضعیت سازگاری:** کاتالوگ فعلی ۳۳ مدل از ۱۱ برند دارد. سه پروفایل ایرانسل شبیه‌ساز اختصاصی دارند و سایر مدل‌ها در شبیه‌ساز عمومی قابل انتخاب‌اند. هیچ‌یک از این شبیه‌سازها سازگاری سخت‌افزاری را اثبات نمی‌کند و هیچ مودم فیزیکی را کنترل نمی‌کند.

## Brands / برندها
Irancell (ایرانسل) · Hamrah-e Aval (همراه اول / MCI) · TP-Link · Huawei · ZTE · D-Link · MikroTik · Samsung · Apple · ASUS (ایسوس) · Nokia (نوکیا)

[Device guides / راهنمای مدل‌ها](docs/DEVICE-GUIDES.md) · [Capability matrix / ماتریس قابلیت‌ها](docs/CAPABILITY-MATRIX.md)

## Simulator features / قابلیت‌های شبیه‌ساز
Dashboard and synthetic telemetry, Wi-Fi and guest network, LAN/DHCP, WAN/APN, connected clients, firewall/NAT, parental-control lists, port forwarding, synthetic SMS, system settings, simulated reboot/reset, QoS configuration, VPN placeholders, IPv6 settings, DNS/DoH flags, mesh placeholders, synthetic diagnostics, security checklist, automation schedule, monitoring settings, in-memory backup snapshot, and event log.

**These are local simulator operations only.** A VPN form does not create a VPN tunnel; diagnostics are synthetic, not live ping/traceroute; firmware update, mesh pairing, live monitoring, and real-device backup/restore are not implemented by the simulator.

## Quick start / راه‌اندازی سریع
Requirements: Python 3.10+; no third-party packages.
```bash
git clone https://github.com/amirhossin1395/AHM-Router-Manager.git
cd AHM-Router-Manager
python run.py
```
Open http://127.0.0.1:8080

### راه‌اندازی فارسی
۱. Python 3.10 یا جدیدتر نصب کنید. ۲. مخزن را دریافت کنید. ۳. در پوشه پروژه `python run.py` را اجرا کنید. ۴. مرورگر را در `http://127.0.0.1:8080` باز کنید. ۵. مدل را از فهرست بالای پنل انتخاب کنید. ۶. از منوی کناری بین بخش‌ها جابه‌جا شوید. تمام عملیات فقط در حافظه شبیه‌ساز انجام می‌شوند.

## API
- `GET /api/health`
- `GET /api/models` — models with simulator profiles
- `GET /api/catalog` — catalog records and compatibility status
- `GET /api/capabilities` — feature status matrix
- `GET /api/adapters`
- `GET /api/state/{model-id}`
- `POST /api/action/{model-id}` — simulator-only operations

## Tests / تست‌ها
```bash
python -m unittest discover -s tests -v
```

## Security boundary / مرز امنیتی
The server binds to loopback only. Do not expose it to LAN or the public internet. Do not enter real router passwords. POST requests require JSON and reject cross-origin browser requests. Real hardware support requires documented vendor interfaces, authenticated sessions, CSRF defenses, secret protection, strict target validation, capability negotiation, explicit confirmation, audit logging, and repeatable tests against exact hardware and firmware.

سرور فقط روی loopback اجرا می‌شود. آن را در اینترنت یا شبکه عمومی منتشر نکنید و رمز واقعی مودم را وارد نکنید. درخواست‌های POST باید JSON باشند و درخواست‌های مرورگر از مبدأ دیگر رد می‌شوند. اتصال واقعی به API مستند سازنده، نشست احراز هویت‌شده، محافظت CSRF، نگهداری امن رمزها، اعتبارسنجی مقصد، تشخیص قابلیت، تأیید کاربر، گزارش ممیزی و آزمایش روی مدل و Firmware دقیق نیاز دارد.

**Maintainer:** AHMDEV · **Copyright:** C-2026 · **License:** MIT
