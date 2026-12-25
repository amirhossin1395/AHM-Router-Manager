# AHM Router Manager

**Professional local-first router management workspace** · **AHMDEV** · **C-2026**

AHM Router Manager is an open-source project for a unified, model-aware router management experience. It combines a bilingual Persian/English dashboard, a device catalog, setup documentation, and a hardware-free simulator milestone.

> **Compatibility notice:** Irancell (ایرانسل) FD-i40 B1, FD-i40 B2 and TF-i60 H1 are simulator-only. Hamrah-e Aval (همراه اول / MCI) and other catalog entries currently have bilingual documentation only. No physical router is contacted by the simulator.

## فارسی | معرفی
AHM Router Manager پروژه‌ای متن‌باز برای تجربه یکپارچه مدیریت مودم و روتر است. هدف، ارائه پنل حرفه‌ای، رابط فارسی و انگلیسی، کاتالوگ مدل‌محور و راهنمای راه‌اندازی جداگانه هر دستگاه است.

**وضعیت فعلی:** سه مدل ایرانسل (Irancell) فقط پروفایل شبیه‌ساز دارند. مدل‌های همراه اول (Hamrah-e Aval / MCI) و سایر برندها فعلاً مستندات و کاتالوگ دارند؛ اتصال و کنترل سخت‌افزاری تأیید نشده است. شبیه‌ساز هیچ فرمانی به مودم فیزیکی نمی‌فرستد.

## Device setup guides | راهنمای همه مدل‌ها
[Complete bilingual model guide index / فهرست کامل راهنمای مدل‌ها](docs/DEVICE-GUIDES.md)

- [Irancell (ایرانسل) FD-i40 B1](devices/irancell/fd-i40-b1/README.md) · [FD-i40 B2](devices/irancell/fd-i40-b2/README.md) · [TF-i60 H1](devices/irancell/tf-i60-h1/README.md)
- [Hamrah-e Aval (همراه اول / MCI) HA4100-R](devices/hamrah-aval/ha4100-r/README.md) · [HA4200](devices/hamrah-aval/ha4200/README.md) · [HA4400](devices/hamrah-aval/ha4400/README.md)
- [TP-Link](devices/tp-link/) · [Huawei](devices/huawei/) · [ZTE](devices/zte/) · [D-Link](devices/d-link/) · [MikroTik](devices/mikrotik/) · [Samsung](devices/samsung/) · [Apple](devices/apple/)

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
۱. Python 3.10 یا جدیدتر نصب کنید. ۲. مخزن را دریافت کنید. ۳. در پوشه پروژه `python run.py` را اجرا کنید. ۴. مرورگر را به `http://127.0.0.1:8080` باز کنید. ۵. برای تغییر زبان از دکمه زبان استفاده کنید. وضعیت Simulator به معنی عدم اتصال به مودم واقعی است.

## API
- `GET /api/health`
- `GET /api/models`
- `GET /api/adapters`
- `GET /api/state/{model-id}`
- `POST /api/action/{model-id}`

## Tests
```bash
python -m unittest discover -s tests -v
```

## Compatibility status
| Status | Meaning |
|---|---|
| Catalog | Documentation only |
| Simulated | Local synthetic data only |
| Documented | Reliable model/firmware documentation |
| Implemented | Adapter code exists |
| Verified | Tested on exact model and firmware |

## Security
The development server binds to loopback only. Do not expose it to the public internet or enter real router passwords. Use only equipment you own or are authorized to administer. Real-device writes require authentication, CSRF defenses, strict target validation, secret handling, explicit confirmation, and audit logging.

See [SECURITY.md](SECURITY.md), [Adapter guide](docs/ADAPTERS.md), and [Device guides](docs/DEVICE-GUIDES.md).

**Maintainer:** AHMDEV · **Copyright:** C-2026 · **License:** MIT