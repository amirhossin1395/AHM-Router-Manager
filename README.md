# AHM Router Manager

**Professional local-first router management workspace** · **AHMDEV** · **C-2026**

AHM Router Manager is an open-source, bilingual (Persian/English) workspace for a unified router-management experience. It includes a searchable catalog, capability matrix, multi-model local simulator, and an extensible adapter architecture.

> **Compatibility truth:** the catalog contains 63 model records across 21 brands. Three Irancell profiles are dedicated simulators; the other 60 models use generic independent simulator profiles. No simulator proves hardware compatibility or contacts a physical router.

## فارسی | معرفی
AHM Router Manager یک پروژه متن‌باز و دوزبانه برای مدیریت یکپارچه مودم و روتر است. کاتالوگ شامل **۶۳ مدل از ۲۱ برند** است. سه مدل ایرانسل شبیه‌ساز اختصاصی و ۶۰ مدل دیگر پروفایل شبیه‌ساز عمومی و مستقل دارند. هیچ‌یک سازگاری سخت‌افزاری را اثبات نمی‌کند و هیچ مودم فیزیکی را کنترل نمی‌کند.

## Brands / برندها
Irancell · Hamrah-e Aval / MCI · TP-Link · Huawei · ZTE · D-Link · MikroTik · Samsung · Apple · ASUS · Nokia · NETGEAR · Linksys · Tenda · Mercusys · Xiaomi · GL.iNet · Zyxel · DrayTek · Ubiquiti · Cisco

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

## Tests / تست‌ها
```bash
python -m unittest discover -s tests -v
```

## Security boundary / مرز امنیتی
The server binds to loopback only. Do not expose it to LAN or the public internet. Do not enter real router passwords. Real hardware support requires documented vendor interfaces, authenticated sessions, CSRF defenses, secret protection, strict target validation, capability negotiation, explicit confirmation, audit logging, and repeatable tests against exact hardware and firmware.

سرور فقط روی loopback اجرا می‌شود. آن را در اینترنت یا شبکه عمومی منتشر نکنید و رمز واقعی مودم را وارد نکنید. اتصال واقعی به API مستند سازنده، نشست احراز هویت‌شده، محافظت CSRF، نگهداری امن رمزها، اعتبارسنجی مقصد، تشخیص قابلیت، تأیید کاربر، گزارش ممیزی و آزمایش روی مدل و Firmware دقیق نیاز دارد.

**Maintainer:** AHMDEV · **Copyright:** C-2026 · **License:** MIT
