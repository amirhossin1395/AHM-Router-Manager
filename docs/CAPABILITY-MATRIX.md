# Capability Matrix / ماتریس قابلیت‌ها

**AHMDEV · C-2026**

## Catalog / کاتالوگ
- 31 brands / ۳۱ برند
- 93 model records / ۹۳ مدل ثبت‌شده
- Catalog listing is not proof of hardware compatibility.

## Hardware research status / وضعیت پژوهش سخت‌افزار
Manufacturer-published hardware specification profiles currently exist for 60 models:
- Existing profiles cover ASUS, MikroTik, Xiaomi, GL.iNet, MERCUSYS, Ubiquiti, Linksys, NETGEAR, Synology, Keenetic, DrayTek, AVM, Nokia, TP-Link, D-Link, ZTE, NETIS, Buffalo, Zyxel, Tenda, Cisco, eero and TOTOLINK.
- Newly documented: Keenetic Titan KN-1811, Buffalo WSR-5400AX6S/WSR-3200AX4S, TOTOLINK X5000R/A720R/A3002RU, Tenda 4G09, MERCUSYS MB110-4G, Nokia FastMile Gateway 4, Zyxel Armor G5, and D-Link DWR-930M.

The remaining 33 catalog records are explicitly marked `not_researched`; no hardware values are guessed. Regional variants and hardware revisions must be checked against the physical label.

مشخصات منتشرشده سازنده فعلاً برای ۶۰ مدل ثبت شده است. ۳۳ مدل دیگر تا یافتن منبع معتبر، بررسی‌نشده هستند و برای آن‌ها مشخصات سخت‌افزاری حدس زده نمی‌شود.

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
