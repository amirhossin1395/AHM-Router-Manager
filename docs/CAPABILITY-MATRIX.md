# Capability Matrix / ماتریس قابلیت‌ها

**AHMDEV · C-2026**

## Catalog / کاتالوگ
- 31 brands / ۳۱ برند
- 93 model records / ۹۳ مدل ثبت‌شده
- Catalog listing is not proof of hardware compatibility.
- Manufacturer hardware research is stored separately from exact-device verification.

## Hardware research status / وضعیت پژوهش سخت‌افزار
The hardware catalog currently contains manufacturer-published specification profiles for 11 models: ASUS RT-AX58U, RT-AX86U, RT-AX88U; MikroTik RB941-2nD; Xiaomi AX3000T; GL.iNet GL-MT6000 and GL-AXT1800; MERCUSYS MR70X; Ubiquiti UniFi Dream Router and EdgeRouter X; Linksys MR7350.

For the other 82 catalog entries, the hardware specifications are marked `not_researched`; no CPU, RAM, flash, radio, LTE category, or port layout is guessed. Regional variants and hardware revisions must be checked against the physical label.

Manufacturer specs are model-level public facts, not proof that the user's exact device or firmware matches them. Every profile keeps `hardware_verified: false`.

## API / رابط برنامه‌نویسی
- `GET /api/hardware`: returns hardware research for all 93 models.
- `GET /api/hardware/{model_id}`: returns one model's profile.
- `GET /api/catalog`: each model now includes a `hardware` profile.
- `GET /api/live-capabilities`: live write allow-list and simulator/live distinction.

## Live write boundary / محدوده تغییرات زنده
- MikroTik RouterOS REST: system identity and DNS only.
- OpenWrt, FRITZ!Box TR-064 and UniFi Network: no live writes implemented.
- Wi-Fi, LAN, WAN, DHCP, firewall, NAT, VPN, QoS, mesh, firmware, reboot and restore remain unavailable as physical-device writes unless an adapter explicitly implements them.
- No physical model/firmware combination has been certified.

## Simulator boundary / محدوده شبیه‌ساز
All other dashboard operations remain simulator-only. The simulator never sends its synthetic state to a physical router.
