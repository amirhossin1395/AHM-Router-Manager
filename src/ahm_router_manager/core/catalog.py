"""Device catalog. Catalog presence is not proof of hardware compatibility."""
from __future__ import annotations

from ahm_router_manager.core.hardware import get_hardware_profile

BRANDS = [
("irancell","Irancell","ایرانسل",[("fd-i40-b1","FD-i40 B1"),("fd-i40-b2","FD-i40 B2"),("tf-i60-h1","TF-i60 H1")]),
("hamrah-aval","Hamrah-e Aval / MCI","همراه اول / MCI",[("ha4100-r","HA4100-R"),("ha4200","HA4200"),("ha4400","HA4400")]),
("tp-link","TP-Link","تی‌پی‌لینک",[("archer-mr200","Archer MR200"),("archer-mr600","Archer MR600"),("tl-mr6400","TL-MR6400")]),
("huawei","Huawei","هواوی",[("b315s-607","B315s-607"),("b612","B612"),("b622","B622")]),
("zte","ZTE","زدتی‌ای",[("mc801a","MC801A"),("mf253s","MF253S"),("mf286c","MF286C")]),
("d-link","D-Link","دی‌لینک",[("dwr-920","DWR-920"),("dwr-930m","DWR-930M"),("dwr-953","DWR-953")]),
("mikrotik","MikroTik","میکروتیک",[("rb2011uias","RB2011UiAS"),("rb941-2nd","RB941-2nD"),("rbd52g","RBD52G")]),
("samsung","Samsung","سامسونگ",[("gt-b3800","GT-B3800"),("sm-v100t","SM-V100T"),("sm-v101f","SM-V101F")]),
("apple","Apple","اپل",[("airport-express-a1392","AirPort Express A1392"),("airport-extreme-a1521","AirPort Extreme A1521"),("airport-time-capsule-a1470","Time Capsule A1470")]),
("asus","ASUS","ایسوس",[("rt-ax58u","RT-AX58U"),("rt-ax86u","RT-AX86U"),("rt-ax88u","RT-AX88U")]),
("nokia","Nokia","نوکیا",[("fastmile-5g-gateway-3-2","FastMile 5G Gateway 3.2"),("fastmile-gateway-4","FastMile Gateway 4"),("wifi-beacon-g6","WiFi Beacon 6")]),
("netgear","NETGEAR","نت‌گیر",[("nighthawk-mr6550","Nighthawk M6 Pro MR6550"),("rax50","Nighthawk RAX50"),("orbi-rbk752","Orbi RBK752")]),
("linksys","Linksys","لینک‌سیس",[("mr7350","MR7350"),("mr7500","MR7500"),("mx4200","Velop MX4200")]),
("tenda","Tenda","تندا",[("rx9-pro","RX9 Pro"),("ac10u","AC10U"),("4g09","4G09")]),
("mercusys","Mercusys","مرکوسیس",[("mr70x","MR70X"),("mr80x","MR80X"),("mb110-4g","MB110-4G")]),
("xiaomi","Xiaomi","شیائومی",[("ax3000t","Router AX3000T"),("ax6000","Router AX6000"),("4a-gigabit","Mi Router 4A Gigabit Edition")]),
("gl-inet","GL.iNet","جی‌ال.آی‌نت",[("gl-mt6000","Flint 2 (GL-MT6000)"),("gl-mt3000","Beryl AX (GL-MT3000)"),("gl-axt1800","Slate AX (GL-AXT1800)")]),
("zyxel","Zyxel","زایکسل",[("nr5103e","NR5103E"),("armor-g5","Armor G5"),("vmg8825-t50","VMG8825-T50")]),
("draytek","DrayTek","درایتک",[("vigor-2865","Vigor 2865"),("vigor-2927","Vigor 2927"),("vigor-2765","Vigor 2765")]),
("ubiquiti","Ubiquiti","یوبیکویتی",[("unifi-dream-router","UniFi Dream Router (UDR)"),("udm-se","UniFi Dream Machine SE"),("edgerouter-x","EdgeRouter X")]),
("cisco","Cisco","سیسکو",[("rv160","RV160"),("rv340","RV340"),("rv345","RV345")]),
("avm","AVM","ای‌وی‌ام",[("fritzbox-7590-ax","FRITZ!Box 7590 AX"),("fritzbox-6690-cable","FRITZ!Box 6690 Cable"),("fritzbox-6850-5g","FRITZ!Box 6850 5G")]),
("keenetic","Keenetic","کینتیک",[("hopper-kn-3811","Hopper (KN-3811)"),("titan-kn-1811","Titan (KN-1811)"),("hero-4g-plus-kn-2311","Hero 4G+ (KN-2311)")]),
("arris","ARRIS","آریس",[("surfboard-g36","SURFboard G36"),("sbg8300","SURFboard SBG8300"),("nvg468mq","NVG468MQ")]),
("motorola","Motorola","موتورولا",[("mg8702","MG8702"),("mg7700","MG7700"),("mh7022","MH7022")]),
("eero","eero","ایرو",[("eero-pro-6e","eero Pro 6E"),("eero-max-7","eero Max 7"),("eero-6-plus","eero 6+")]),
("belkin","Belkin","بلکین",[("rt3200","RT3200"),("rt1800","RT1800"),("rt1900a","RT1900A")]),
("synology","Synology","سینولوژی",[("rt6600ax","RT6600ax"),("wrx560","WRX560"),("rt2600ac","RT2600ac")]),
("buffalo","Buffalo","بافالو",[("wxr-6000ax12s","WXR-6000AX12S"),("wsr-5400ax6s","WSR-5400AX6S"),("wsr-3200ax4s","WSR-3200AX4S")]),
("totolink","TOTOLINK","توتولینک",[("x5000r","X5000R"),("a720r","A720R"),("a3002ru","A3002RU")]),
("netis","NETIS","نتیس",[("n6","N6"),("n4","N4"),("wf2780","WF2780")]),
]

CAPABILITIES = [
("overview","Dashboard & overview","داشبورد و نمای کلی","simulator"),
("wan","WAN / Internet","اینترنت و WAN","simulator"),
("cellular","SIM, APN & cellular radio","سیم‌کارت، APN و شبکه موبایل","simulator"),
("wifi","Wi-Fi bands, SSID & security","باندهای Wi-Fi، نام شبکه و امنیت","simulator"),
("guest_wifi","Guest Wi-Fi","شبکه مهمان","simulator"),
("lan_dhcp","LAN, DHCP & reservations","شبکه محلی، DHCP و رزرو IP","simulator"),
("clients","Connected clients & traffic","دستگاه‌های متصل و ترافیک","simulator"),
("firewall","Firewall, NAT & filtering","فایروال، NAT و فیلتر","simulator"),
("port_forwarding","Port forwarding","انتقال پورت","simulator"),
("vpn","VPN client / server","سرویس‌گیرنده و سرور VPN","simulator"),
("qos","QoS & bandwidth limits","مدیریت کیفیت و محدودیت پهنای باند","simulator"),
("mesh","Mesh & roaming","شبکه مش و رومینگ","simulator"),
("ipv6","IPv6","IPv6","simulator"),
("dns","DNS, DoH & filtering","DNS، رمزگذاری DNS و فیلتر","simulator"),
("parental","Parental controls & schedules","کنترل والدین و زمان‌بندی","simulator"),
("diagnostics","Ping, traceroute & diagnostics","Ping، Traceroute و عیب‌یابی","simulator"),
("firmware","Firmware inventory & safe update","اطلاعات و به‌روزرسانی امن Firmware","planned"),
("backup","Configuration backup / restore","پشتیبان‌گیری و بازیابی تنظیمات","simulator"),
("monitoring","Monitoring, charts & alerts","پایش، نمودار و هشدار","simulator"),
("logs","Audit & system logs","گزارش رویداد و سیستم","simulator"),
("sms","SMS inbox (cellular models)","صندوق پیامک (مدل‌های سیم‌کارتی)","simulator"),
("security","Security checks & hardening","بررسی امنیت و امن‌سازی","simulator"),
("multiwan","Multi-WAN & failover","چند WAN و اتصال جایگزین","simulator"),
("automation","Schedules & automation","زمان‌بندی و خودکارسازی","simulator"),
("api","Local API & integrations","API محلی و یکپارچه‌سازی","planned"),
]

def get_catalog():
    dedicated = {"fd-i40-b1", "fd-i40-b2", "tf-i60-h1"}
    return [
        {"id": mid, "brand_id": bid, "brand": brand, "brand_fa": brand_fa,
         "model": model,
         "status": "simulated-dedicated" if mid in dedicated else "simulated-generic",
         "guide": f"devices/{bid}/{mid}/README.md",
         "adapter": f"devices/{bid}/{mid}/adapter.py",
         "hardware_verified": False,
         "hardware": get_hardware_profile(mid)}
        for bid, brand, brand_fa, models in BRANDS for mid, model in models
    ]

def get_capabilities():
    return [{"id": k, "name": n, "name_fa": nf, "status": s} for k, n, nf, s in CAPABILITIES]
