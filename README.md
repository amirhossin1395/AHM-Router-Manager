# AHM Router Manager

**Professional local-first router management workspace** · **AHMDEV** · **C-2026**

AHM Router Manager is an open-source project for a unified, model-aware router management experience. It combines a bilingual Persian/English dashboard, searchable device catalog, setup documentation, a capability roadmap, and a hardware-free simulator milestone.

> **Compatibility notice:** Irancell (ایرانسل) FD-i40 B1, FD-i40 B2 and TF-i60 H1 are simulator-only. Hamrah-e Aval (همراه اول / MCI), ASUS, Nokia and all other catalog entries currently have documentation/catalog records only. No physical router is contacted by the simulator.

## فارسی | معرفی
AHM Router Manager پروژه‌ای متن‌باز برای تجربه یکپارچه مدیریت مودم و روتر است. این پروژه شامل داشبورد دوزبانه فارسی/انگلیسی، کاتالوگ قابل جست‌وجوی دستگاه‌ها، مستندات مدل‌محور، نقشه راه قابلیت‌ها و شبیه‌ساز بدون سخت‌افزار است.

**وضعیت فعلی:** سه مدل ایرانسل فقط پروفایل شبیه‌ساز دارند. مدل‌های همراه اول (Hamrah-e Aval / MCI)، ASUS (ایسوس)، Nokia (نوکیا) و سایر برندها فعلاً فقط در کاتالوگ و مستندات قرار دارند؛ اتصال و کنترل سخت‌افزاری تأیید نشده است. شبیه‌ساز هیچ فرمانی به مودم فیزیکی نمی‌فرستد.

## Device catalog | کاتالوگ دستگاه‌ها
[Complete bilingual model guide index / فهرست کامل راهنمای مدل‌ها](docs/DEVICE-GUIDES.md)

Brands currently listed: Irancell, Hamrah-e Aval / MCI, TP-Link, Huawei, ZTE, D-Link, MikroTik, Samsung, Apple, ASUS, Nokia.

The local dashboard includes a searchable catalog and capability status page. See [Capability matrix / ماتریس قابلیت‌ها](docs/CAPABILITY-MATRIX.md).

## Current simulator dashboard
Overview, synthetic radio metrics, Wi-Fi/guest Wi-Fi, LAN/DHCP, WAN/APN/DNS, connected clients, firewall, parental controls, port forwarding, synthetic SMS, system settings, simulated reboot/reset, event log, Persian RTL and English LTR.

**All controls operate on simulator memory only.** Their appearance does not establish that a physical model or firmware supports them.

## Quick start | راه‌اندازی سریع
Requirements: Python 3.10+; no third-party packages.
```bash
git clone https://github.com/amirhossin1395/AHM-Router-Manager.git
cd AHM-Router-Manager
python run.py
```
Open http://127.0.0.1:8080

### راه‌اندازی فارسی
۱. Python 3.10 یا جدیدتر نصب کنید. ۲. مخزن را دریافت کنید. ۳. در پوشه پروژه `python run.py` را اجرا کنید. ۴. مرورگر را به `http://127.0.0.1:8080` باز کنید. ۵. از دکمه زبان برای تغییر زبان استفاده کنید. وضعیت Simulator به معنی عدم اتصال به مودم واقعی است.

## Read-only API
- `GET /api/health`
- `GET /api/models` — simulator models only
- `GET /api/catalog` — all catalog records, not hardware compatibility
- `GET /api/capabilities` — capability roadmap and statuses
- `GET /api/adapters`
- `GET /api/state/{model-id}`
- `POST /api/action/{model-id}` — simulator actions only

## Tests
```bash
python -m unittest discover -s tests -v
```

## Compatibility status
| Status | Meaning |
|---|---|
| Catalog-only | Documentation/catalog record only |
| Simulator-only | Local synthetic data only |
| Documented | Reliable model/firmware documentation |
| Implemented | Adapter code exists and is tested |
| Verified | Tested on exact model and firmware |

## Security
The development server binds to loopback only. Do not expose it to the public internet or enter real router passwords. Use only equipment you own or are authorized to administer. Real-device writes require authentication, CSRF defenses, strict target validation, secret handling, explicit confirmation, and audit logging.

See [SECURITY.md](SECURITY.md), [Adapter guide](docs/ADAPTERS.md), [Capability matrix](docs/CAPABILITY-MATRIX.md), and [Device guides](docs/DEVICE-GUIDES.md).

**Maintainer:** AHMDEV · **Copyright:** C-2026 · **License:** MIT
