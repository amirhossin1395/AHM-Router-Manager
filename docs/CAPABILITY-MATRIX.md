# Capability Matrix / ماتریس قابلیت‌ها

**AHMDEV · C-2026**

## Current implementation boundary / محدوده فعلی
The catalog contains **63 model records across 21 brands**. All 63 models receive an independent in-memory simulator state. Three Irancell profiles retain their dedicated simulator identity; the other 60 use a generic simulator profile. No profile proves hardware compatibility or contacts a physical router.

کاتالوگ شامل **۶۳ مدل از ۲۱ برند** است. هر ۶۳ مدل وضعیت شبیه‌ساز مستقل در حافظه دارند. سه مدل ایرانسل پروفایل شبیه‌ساز اختصاصی و ۶۰ مدل دیگر پروفایل عمومی دارند. هیچ‌یک سازگاری سخت‌افزاری را اثبات نمی‌کند و با مودم واقعی ارتباط برقرار نمی‌کند.

## Simulator sections / بخش‌های شبیه‌ساز
- Overview and synthetic telemetry / نمای کلی و داده‌های ساختگی
- Wi-Fi, guest Wi-Fi and LAN/DHCP / وای‌فای، شبکه مهمان و LAN/DHCP
- WAN/APN/DNS fields / فیلدهای WAN و APN و DNS
- Connected-client list, rename/block actions / فهرست دستگاه‌ها، تغییر نام و مسدودسازی
- Firewall, UPnP, DMZ and MAC-filter settings / فایروال، UPnP، DMZ و فیلتر MAC
- Parental-control domain list / فهرست دامنه‌های کنترل والدین
- Port forwarding / انتقال پورت
- Synthetic SMS inbox / صندوق پیامک ساختگی
- System settings, simulated reboot/reset / تنظیمات سیستم و راه‌اندازی مجدد/بازنشانی آزمایشی
- QoS, VPN, IPv6, DNS, Mesh, diagnostics, security, automation, monitoring and in-memory backup simulation.

**Important:** these are simulator operations, not functioning VPN tunnels, live ping/traceroute, real QoS, mesh pairing, live monitoring, actual firmware flashing, or physical backup/restore. Those require vendor-specific adapters and hardware tests.

## Status definitions / تعریف وضعیت‌ها
| Status | Meaning |
|---|---|
| simulated-dedicated | Dedicated synthetic model profile, not hardware support |
| simulated-generic | Generic synthetic profile, not hardware support |
| implemented | Adapter code exists and is tested |
| verified | Tested on exact hardware revision and firmware |

## Live write status / وضعیت نوشتن زنده

- MikroTik RouterOS REST: system identity and DNS only; all other writes are not implemented.
- OpenWrt ubus, FRITZ!Box TR-064 and UniFi Network: live reads/discovery only; writes are not implemented.
- The full target scope and staged delivery criteria are in [WRITE-ROADMAP.md](WRITE-ROADMAP.md).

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
