# راهنمای راه‌اندازی مدل‌ها | Device Setup Guides

تمام صفحات مدل به فارسی و انگلیسی هستند. وجود یک مدل در کاتالوگ به معنی اتصال یا پشتیبانی سخت‌افزاری نیست.

All model records are bilingual catalog entries. Listing a model does not imply live connectivity or verified hardware support.

## برندها | Brands and models

| Brand | Models |
|---|---|
| Irancell (ایرانسل) | FD-i40 B1, FD-i40 B2, TF-i60 H1 |
| Hamrah-e Aval (همراه اول / MCI) | HA4100-R, HA4200, HA4400 |
| TP-Link | Archer MR200, Archer MR600, TL-MR6400 |
| Huawei | B315s-607, B612, B622 |
| ZTE | MC801A, MF253S, MF286C |
| D-Link | DWR-920, DWR-930M, DWR-953 |
| MikroTik | RB2011UiAS, RB941-2nD, RBD52G |
| Samsung | GT-B3800, SM-V100T, SM-V101F |
| Apple | AirPort Express A1392, AirPort Extreme A1521, Time Capsule A1470 |
| ASUS | RT-AX58U, RT-AX86U, RT-AX88U |
| Nokia | FastMile 5G Gateway 3.2, FastMile Gateway 4, WiFi Beacon 6 |
| NETGEAR | Nighthawk M6 Pro MR6550, Nighthawk RAX50, Orbi RBK752 |
| Linksys | MR7350, MR7500, Velop MX4200 |
| Tenda | RX9 Pro, AC10U, 4G09 |
| Mercusys | MR70X, MR80X, MB110-4G |
| Xiaomi | Router AX3000T, Router AX6000, Mi Router 4A Gigabit Edition |
| GL.iNet | Flint 2 (GL-MT6000), Beryl AX (GL-MT3000), Slate AX (GL-AXT1800) |
| Zyxel | NR5103E, Armor G5, VMG8825-T50 |
| DrayTek | Vigor 2865, Vigor 2927, Vigor 2765 |
| Ubiquiti | UniFi Dream Router (UDR), UniFi Dream Machine SE, EdgeRouter X |
| Cisco | RV160, RV340, RV345 |
| AVM (ای‌وی‌ام) | FRITZ!Box 7590 AX, FRITZ!Box 6690 Cable, FRITZ!Box 6850 5G |
| Keenetic (کینتیک) | Hopper (KN-3811), Titan (KN-1811), Hero 4G+ (KN-2311) |
| ARRIS (آریس) | SURFboard G36, SURFboard SBG8300, NVG468MQ |
| Motorola (موتورولا) | MG8702, MG7700, MH7022 |
| eero (ایرو) | eero Pro 6E, eero Max 7, eero 6+ |
| Belkin (بلکین) | RT3200, RT1800, RT1900A |
| Synology (سینولوژی) | RT6600ax, WRX560, RT2600ac |
| Buffalo (بافالو) | WXR-6000AX12S, WSR-5400AX6S, WSR-3200AX4S |
| TOTOLINK (توتولینک) | X5000R, A720R, A3002RU |
| NETIS (نتیس) | N6, N4, WF2780 |

**Total / مجموع:** 31 brands · 93 model records.\n\n## Hardware research / پژوهش سخت‌افزار\nManufacturer-published specifications are currently indexed for 22 models: ASUS RT-AX58U, RT-AX86U, RT-AX88U; MikroTik RB941-2nD; Xiaomi AX3000T; GL.iNet Flint 2 (GL-MT6000) and Slate AX (GL-AXT1800); MERCUSYS MR70X; Ubiquiti UniFi Dream Router and EdgeRouter X; Linksys MR7350; NETGEAR Nighthawk M6 Pro MR6550; Synology RT6600ax, WRX560 and RT2600ac. The remaining 71 models are marked not researched.\n\nمشخصات رسمی سازنده فعلاً برای ۲۲ مدل ثبت شده است. ۷۱ مدل دیگر تا زمان یافتن منبع معتبر، بدون حدس‌زدن CPU، RAM، حافظه، مودم سلولی یا پورت‌ها، بررسی‌نشده باقی می‌مانند.\n\nUse `GET /api/hardware` for all profiles and `GET /api/hardware/{model_id}` for one model.

## وضعیت پشتیبانی | Support status
- **simulated-dedicated:** dedicated synthetic profile; no hardware support claim.
- **simulated-generic:** generic local simulator profile; no hardware support claim.
- **implemented:** adapter code exists and is tested.
- **verified:** tested on the exact hardware revision and firmware.

## راه‌اندازی امن | Safe setup
1. مدل و Hardware Revision را از برچسب دستگاه بررسی کنید.
2. راهنمای رسمی سازنده و Firmware متناسب با منطقه و Revision را دریافت کنید.
3. فقط از نشانی مدیریتی مستند سازنده یا برچسب دستگاه استفاده کنید.
4. پیش از تغییر تنظیمات، از روش رسمی سازنده نسخه پشتیبان تهیه کنید.
5. رمز مدیریت و کلید Wi-Fi را در این شبیه‌ساز وارد نکنید.

هیچ‌یک از ۹۰ مدل جدید در این مرحله آداپتور سخت‌افزاری ندارد. هر ۹۳ مدل پروفایل شبیه‌ساز مستقل دارند؛ سه مدل ایرانسل اختصاصی و ۹۰ مدل دیگر عمومی هستند. هیچ دستگاه واقعی متصل نمی‌شود.
