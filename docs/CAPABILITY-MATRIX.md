# Capability Matrix / ماتریس قابلیت‌ها

**AHMDEV · C-2026**

## Catalog / کاتالوگ
- 31 brands / ۳۱ برند
- 93 model records / ۹۳ مدل ثبت‌شده
- Catalog listing is not proof of hardware compatibility.

## Hardware research status / وضعیت پژوهش سخت‌افزار
Manufacturer-published hardware specification profiles currently exist for **68 of 93 models**:
- Profiles cover ASUS, MikroTik, Xiaomi, GL.iNet, MERCUSYS, Ubiquiti, Linksys, NETGEAR, Synology, Keenetic, DrayTek, AVM, Nokia, TP-Link, D-Link, ZTE, NETIS, Buffalo, Zyxel, Tenda, Cisco, eero, TOTOLINK, Huawei, Belkin and other listed manufacturers.
- Recently documented additions include Xiaomi Mi Router 4A Gigabit Edition, Belkin RT3200 and RT1800, Huawei B612/B622, MikroTik hAP ac² (RBD52G), NETIS WF2780, Buffalo WSR-3200AX4S and other models listed in `src/ahm_router_manager/core/hardware.py`.

The remaining **25 catalog records** are explicitly treated as `not_researched`; no hardware values are guessed. Regional variants and hardware revisions must be checked against the physical label.

مشخصات سخت‌افزاری منتشرشده توسط سازنده برای **۶۸ مدل از مجموع ۹۳ مدل** ثبت شده است. **۲۵ مدل دیگر** تا زمان یافتن منبع معتبر، بررسی‌نشده باقی می‌مانند و هیچ مشخصه‌ای برای آن‌ها حدس زده نمی‌شود.

Manufacturer specs are model-level public facts, not proof that the user's exact device or firmware matches them. Every profile keeps `hardware_verified: false`.

## API / رابط برنامه‌نویسی
- `GET /api/hardware`: returns hardware research for all 93 models.
- `GET /api/hardware/{model_id}`: returns one model's profile.
- `GET /api/catalog`: each model includes its `hardware` profile.
- `GET /api/live-capabilities`: live write allow-list and simulator/live distinction.

## Live write boundary / محدوده تغییرات زنده
- MikroTik RouterOS REST: system identity, DNS, NAT port-forward creation, narrow forward-chain source-IP blocking, simple-queue QoS creation, DHCP static lease reservation, and guarded WireGuard peer provisioning. Every operation uses a server-side 90-second single-use preview token, exact payload/target binding, stale-state re-read, explicit commit confirmation, and read-back verification. Port forwarding opens an internet-facing port; firewall blocking is IPv4 and client-to-WAN only; static DHCP leases are not automatically conflict-probed; simple queues may be bypassed by FastTrack.
- Direct legacy write endpoint is disabled; the UI uses `/plan` then `/commit`.
- `GET /api/audit` returns bounded metadata-only events; no credentials, passwords, API keys, or preview tokens are recorded.
- OpenWrt ubus UCI: change an existing `wifi-iface` SSID/passphrase and existing `lan` DHCP range using rollback-enabled `uci apply`, read-back and explicit `uci confirm`. FRITZ!Box TR-064 and UniFi Network remain read-only.
- Still unavailable as physical-device writes: generic LAN/WAN changes, general firewall policy editing (only the narrow source-IP block action is available), VPN protocols other than the listed RouterOS WireGuard peer creation, mesh, firmware, reboot and restore. Wi-Fi/DHCP/NAT/QoS support is partial and protocol-scoped as listed above.
- No physical model/firmware combination has been certified.

## Simulator boundary / محدوده شبیه‌ساز
All other dashboard operations remain simulator-only. The simulator never sends its synthetic state to a physical router.
