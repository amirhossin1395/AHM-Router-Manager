# Capability Matrix / ماتریس قابلیت‌ها

**AHMDEV · C-2026**

## Catalog / کاتالوگ
- 31 brands / ۳۱ برند
- 93 model records / ۹۳ مدل ثبت‌شده
- Catalog listing is not proof of hardware compatibility.

## Hardware research status / وضعیت پژوهش سخت‌افزار
Manufacturer-published hardware specification profiles currently exist for 35 models:
- ASUS: RT-AX58U, RT-AX86U, RT-AX88U
- MikroTik: RB941-2nD
- Xiaomi: AX3000T
- GL.iNet: GL-MT6000, GL-AXT1800
- MERCUSYS: MR70X
- Ubiquiti: UniFi Dream Router, EdgeRouter X
- Linksys: MR7350
- NETGEAR: Nighthawk M6 Pro MR6550
- Synology: RT6600ax, WRX560, RT2600ac
- Keenetic: Hopper KN-3811, Hero 4G+ KN-2311
- DrayTek: Vigor 2865, Vigor 2927, Vigor 2765
- AVM: FRITZ!Box 7590 AX
- Nokia: FastMile 5G Gateway 3.2
- TP-Link: TL-MR6400
- MERCUSYS: MR80X
- NETGEAR: RAX50
- Linksys: MX4200
- Ubiquiti: UniFi Dream Machine SE (UDM-SE)
- TP-Link: Archer MR600
- GL.iNet: Beryl AX (GL-MT3000)
- Linksys: Hydra Pro 6E (MR7500)\n- D-Link: DWR-953 B1 (revision-specific)\n- ZTE: MF286C (regional/carrier variant caveat)\n- NETIS: N6\n- Buffalo: WXR-6000AX12S (Japan-market model)\n- Zyxel: NR5103E (not NR5103EV2)

The remaining 58 catalog records are explicitly marked `not_researched`; no CPU, RAM, flash, radio, LTE category, or port layout is guessed. Regional variants and hardware revisions must be checked against the physical label.

مشخصات منتشرشده سازنده فعلاً برای ۳۵ مدل ثبت شده است. ۵۸ مدل دیگر تا یافتن منبع معتبر، بررسی‌نشده هستند و برای آن‌ها مشخصات سخت‌افزاری حدس زده نمی‌شود.

Manufacturer specs are model-level public facts, not proof that the user's exact device or firmware matches them. Every profile keeps `hardware_verified: false`.

## API / رابط برنامه‌نویسی
- `GET /api/hardware`: returns hardware research for all 93 models.
- `GET /api/hardware/{model_id}`: returns one model's profile.
- `GET /api/catalog`: each model includes its `hardware` profile.
- `GET /api/live-capabilities`: live write allow-list and simulator/live distinction.

## Live write boundary / محدوده تغییرات زنده
- MikroTik RouterOS REST: system identity and DNS only, now guarded by a server-side 90-second single-use preview token, exact payload/target binding, stale-state re-read, explicit commit confirmation, and read-back verification.\n- Direct legacy write endpoint is disabled; the UI uses `/plan` then `/commit`.\n- `GET /api/audit` returns bounded metadata-only events; no credentials, passwords, API keys, or preview tokens are recorded.
- OpenWrt, FRITZ!Box TR-064 and UniFi Network: no live writes implemented.
- Wi-Fi, LAN, WAN, DHCP, firewall, NAT, VPN, QoS, mesh, firmware, reboot and restore remain unavailable as physical-device writes unless an adapter explicitly implements them.
- No physical model/firmware combination has been certified.

## Simulator boundary / محدوده شبیه‌ساز
All other dashboard operations remain simulator-only. The simulator never sends its synthetic state to a physical router.
