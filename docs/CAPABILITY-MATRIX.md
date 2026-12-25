# Capability Matrix / ماتریس قابلیت‌ها

**AHMDEV · C-2026**

## Catalog / کاتالوگ
- 31 brands / ۳۱ برند
- 93 model records / ۹۳ مدل ثبت‌شده
- Catalog listing is not proof of hardware compatibility.

## Hardware research status / وضعیت پژوهش سخت‌افزار
Manufacturer-published hardware specification profiles currently exist for **79 of 93 models**:
- Profiles cover ASUS, MikroTik, Xiaomi, GL.iNet, MERCUSYS, Ubiquiti, Linksys, NETGEAR, Synology, Keenetic, DrayTek, AVM, Nokia, TP-Link, D-Link, ZTE, NETIS, Buffalo, Zyxel, Tenda, Cisco, eero, TOTOLINK, Huawei, Belkin, Apple, ARRIS, Motorola and Irancell.
- Latest additions documented from manufacturer product pages or datasheets: AVM FRITZ!Box 6850 5G, Tenda AC10U, Apple AirPort Express A1392, Apple AirPort Time Capsule A1470, ARRIS SURFboard G36, ARRIS NVG468MQ, NETIS N4 and the operator-published Irancell FD-i40 B2 profile.

One additional profile (Irancell FD-i40 B2) is sourced from the operator's official product listing and is not counted among the 79 manufacturer-sourced profiles. The remaining **13 catalog records** are explicitly treated as `not_researched`; no hardware values are guessed. Regional variants and hardware revisions must be checked against the physical label.

مشخصات سازنده برای **۷۹ مدل** و مشخصات منتشرشده از سوی اپراتور برای **۱ مدل دیگر** ثبت شده است؛ **۱۳ مدل** باقی‌مانده تا یافتن منبع معتبر بررسی‌نشده‌اند و هیچ مشخصه‌ای برای آن‌ها حدس زده نمی‌شود.

### Sources for the latest profiles / منابع پروفایل‌های تازه
- AVM FRITZ!Box 6850 5G: https://fritz.com/en/products/fritz-box-6850-5g-20003180
- Tenda AC10U datasheet: https://www.tenda.cz/sites/Upload/AC10U/AC10U_DS.pdf
- Apple AirPort Express A1392: https://support.apple.com/en-ae/112421
- Apple AirPort Time Capsule A1470: https://support.apple.com/en-mt/112420
- ARRIS SURFboard G36: https://www.surfboard.com/products/cable-modems-with-wifi/g36/
- NETIS N4: https://www.netisru.com/products/N4.html
- ARRIS NVG468MQ: https://www.arris.com/globalassets/resources/data-sheets/nvg468mq.pdf
- Irancell FD-i40 B2 official operator product listing: https://shop.irancell.ir/fa/product/848/
- ARRIS SBG8300 manufacturer datasheet (hosted by ISP): https://www.sparklight.com/~/media/sharepoint/Documents/help-center/sbg8300_data_sheet-_rev_d.pdf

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
- OpenWrt ubus UCI: change an existing `wifi-iface` SSID/passphrase and `lan` DHCP range; add a LAN-to-WAN IPv4 firewall block, WAN-to-LAN port redirect and static DHCP host reservation. All use rollback-enabled `uci apply`, read-back and explicit `uci confirm`. FRITZ!Box TR-064 and UniFi Network remain read-only.
- Still unavailable as physical-device writes: generic LAN/WAN changes, general firewall policy editing (only the narrow source-IP block action is available), VPN protocols other than the listed RouterOS WireGuard peer creation, mesh, firmware, reboot and restore. Wi-Fi/DHCP/NAT/QoS support is partial and protocol-scoped as listed above.
- No physical model/firmware combination has been certified.

## Simulator boundary / محدوده شبیه‌ساز
All other dashboard operations remain simulator-only. The simulator never sends its synthetic state to a physical router.
