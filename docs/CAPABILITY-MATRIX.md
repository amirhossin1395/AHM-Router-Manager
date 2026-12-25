# Capability Matrix / ماتریس قابلیت‌ها

**AHMDEV · C-2026**

## Catalog / کاتالوگ
- 31 brands / ۳۱ برند
- 93 model records / ۹۳ مدل ثبت‌شده
- Catalog listing is not proof of hardware compatibility.

## Hardware research status / وضعیت پژوهش سخت‌افزار
Manufacturer-published hardware specification profiles currently exist for 49 models:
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
- Linksys: Hydra Pro 6E (MR7500)
- D-Link: DWR-953 B1 (revision-specific)
- ZTE: MF286C (regional/carrier variant caveat)
- NETIS: N6
- Buffalo: WXR-6000AX12S (Japan-market model)
- Zyxel: NR5103E (not NR5103EV2)\n- TP-Link: Archer MR200 EU V7.20\n- D-Link: DWR-920 Revision A1\n- MikroTik: RB2011UiAS-IN (without wireless suffix)\n- ZTE: MC801A (regional/operator variant caveat)\n- Tenda: RX9 Pro\n- Cisco: RV160 (wired model)\n- Nokia: WiFi Beacon 6\n- NETGEAR: Orbi RBK752 (RBR750 + RBS750 kit)\n- Cisco: RV340 and RV345 (RV345 wired variant; RV345P/340W excluded)\n- AVM: FRITZ!Box 6690 Cable\n- eero: Pro 6E, Max 7, and 6+ (gateway specifications)

The remaining 44 catalog records are explicitly marked `not_researched`; no CPU, RAM, flash, radio, LTE category, or port layout is guessed. Regional variants and hardware revisions must be checked against the physical label.

مشخصات منتشرشده سازنده فعلاً برای ۴۹ مدل ثبت شده است. ۴۴ مدل دیگر تا یافتن منبع معتبر، بررسی‌نشده هستند و برای آن‌ها مشخصات سخت‌افزاری حدس زده نمی‌شود.

Manufacturer specs are model-level public facts, not proof that the user's exact device or firmware matches them. Every profile keeps `hardware_verified: false`.

## API / رابط برنامه‌نویسی
- `GET /api/hardware`: returns hardware research for all 93 models.
- `GET /api/hardware/{model_id}`: returns one model's profile.
- `GET /api/catalog`: each model includes its `hardware` profile.
- `GET /api/live-capabilities`: live write allow-list and simulator/live distinction.

## Live write boundary / محدوده تغییرات زنده
- MikroTik RouterOS REST: system identity, DNS, NAT port-forward creation, narrow forward-chain source-IP blocking, simple-queue QoS creation, and DHCP static lease reservation. Every operation uses a server-side 90-second single-use preview token, exact payload/target binding, stale-state re-read, explicit commit confirmation, and read-back verification. Port forwarding opens an internet-facing port; firewall blocking is IPv4 and client-to-WAN only; static DHCP leases are not automatically conflict-probed; simple queues may be bypassed by FastTrack.
- Direct legacy write endpoint is disabled; the UI uses `/plan` then `/commit`.
- `GET /api/audit` returns bounded metadata-only events; no credentials, passwords, API keys, or preview tokens are recorded.
- OpenWrt ubus UCI: change an existing `wifi-iface` SSID/passphrase and existing `lan` DHCP range using rollback-enabled `uci apply`, read-back and explicit `uci confirm`. FRITZ!Box TR-064 and UniFi Network remain read-only.
- Still unavailable as physical-device writes: generic LAN/WAN changes, general firewall policy editing (only the narrow source-IP block action is available), VPN, mesh, firmware, reboot and restore. Wi-Fi/DHCP/NAT/QoS support is partial and protocol-scoped as listed above.
- No physical model/firmware combination has been certified.

## Simulator boundary / محدوده شبیه‌ساز
All other dashboard operations remain simulator-only. The simulator never sends its synthetic state to a physical router.
