"""Read-only device catalog and capability roadmap.

Catalog entries are documentation records, not proof of hardware compatibility.
Only the three Irancell profiles are currently backed by the in-memory simulator.
"""
from __future__ import annotations

BRANDS = [
    ("irancell", "Irancell", "ایرانسل", [
        ("fd-i40-b1", "FD-i40 B1"), ("fd-i40-b2", "FD-i40 B2"), ("tf-i60-h1", "TF-i60 H1")]),
    ("hamrah-aval", "Hamrah-e Aval / MCI", "همراه اول / MCI", [
        ("ha4100-r", "HA4100-R"), ("ha4200", "HA4200"), ("ha4400", "HA4400")]),
    ("tp-link", "TP-Link", "تی‌پی‌لینک", [
        ("archer-mr200", "Archer MR200"), ("archer-mr600", "Archer MR600"), ("tl-mr6400", "TL-MR6400")]),
    ("huawei", "Huawei", "هواوی", [
        ("b315s-607", "B315s-607"), ("b612", "B612"), ("b622", "B622")]),
    ("zte", "ZTE", "زدتی‌ای", [
        ("mc801a", "MC801A"), ("mf253s", "MF253S"), ("mf286c", "MF286C")]),
    ("d-link", "D-Link", "دی‌لینک", [
        ("dwr-920", "DWR-920"), ("dwr-930m", "DWR-930M"), ("dwr-953", "DWR-953")]),
    ("mikrotik", "MikroTik", "میکروتیک", [
        ("rb2011uias", "RB2011UiAS"), ("rb941-2nd", "RB941-2nD"), ("rbd52g", "RBD52G")]),
    ("samsung", "Samsung", "سامسونگ", [
        ("gt-b3800", "GT-B3800"), ("sm-v100t", "SM-V100T"), ("sm-v101f", "SM-V101F")]),
    ("apple", "Apple", "اپل", [
        ("airport-express-a1392", "AirPort Express A1392"), ("airport-extreme-a1521", "AirPort Extreme A1521"), ("airport-time-capsule-a1470", "Time Capsule A1470")]),
    ("asus", "ASUS", "ایسوس", [
        ("rt-ax58u", "RT-AX58U"), ("rt-ax86u", "RT-AX86U"), ("rt-ax88u", "RT-AX88U")]),
    ("nokia", "Nokia", "نوکیا", [
        ("fastmile-5g-gateway-3-2", "FastMile 5G Gateway 3.2"), ("fastmile-gateway-4", "FastMile Gateway 4"), ("wifi-beacon-g6", "WiFi Beacon 6")]),
]

CAPABILITIES = [
    ("overview", "Dashboard & overview", "داشبورد و نمای کلی", "simulator"),
    ("wan", "WAN / Internet", "اینترنت و WAN", "simulator"),
    ("cellular", "SIM, APN & cellular radio", "سیم‌کارت، APN و شبکه موبایل", "simulator"),
    ("wifi", "Wi-Fi bands, SSID & security", "باندهای Wi-Fi، نام شبکه و امنیت", "simulator"),
    ("guest_wifi", "Guest Wi-Fi", "شبکه مهمان", "simulator"),
    ("lan_dhcp", "LAN, DHCP & reservations", "شبکه محلی، DHCP و رزرو IP", "simulator"),
    ("clients", "Connected clients & traffic", "دستگاه‌های متصل و ترافیک", "simulator"),
    ("firewall", "Firewall, NAT & filtering", "فایروال، NAT و فیلتر", "simulator"),
    ("port_forwarding", "Port forwarding", "انتقال پورت", "simulator"),
    ("vpn", "VPN client / server", "سرویس‌گیرنده و سرور VPN", "simulator"),
    ("qos", "QoS & bandwidth limits", "مدیریت کیفیت و محدودیت پهنای باند", "simulator"),
    ("mesh", "Mesh & roaming", "شبکه مش و رومینگ", "simulator"),
    ("ipv6", "IPv6", "IPv6", "simulator"),
    ("dns", "DNS, DoH & filtering", "DNS، رمزگذاری DNS و فیلتر", "simulator"),
    ("parental", "Parental controls & schedules", "کنترل والدین و زمان‌بندی", "simulator"),
    ("diagnostics", "Ping, traceroute & diagnostics", "Ping، Traceroute و عیب‌یابی", "simulator"),
    ("firmware", "Firmware inventory & safe update", "اطلاعات و به‌روزرسانی امن Firmware", "planned"),
    ("backup", "Configuration backup / restore", "پشتیبان‌گیری و بازیابی تنظیمات", "simulator"),
    ("monitoring", "Monitoring, charts & alerts", "پایش، نمودار و هشدار", "simulator"),
    ("logs", "Audit & system logs", "گزارش رویداد و سیستم", "simulator"),
    ("sms", "SMS inbox (cellular models)", "صندوق پیامک (مدل‌های سیم‌کارتی)", "simulator"),
    ("security", "Security checks & hardening", "بررسی امنیت و امن‌سازی", "simulator"),
    ("multiwan", "Multi-WAN & failover", "چند WAN و اتصال جایگزین", "simulator"),
    ("automation", "Schedules & automation", "زمان‌بندی و خودکارسازی", "simulator"),
    ("api", "Local API & integrations", "API محلی و یکپارچه‌سازی", "planned"),
]

def get_catalog():
    rows = []
    simulated = {"fd-i40-b1", "fd-i40-b2", "tf-i60-h1"}
    for brand_id, brand, brand_fa, models in BRANDS:
        for model_id, model in models:
            rows.append({
                "id": model_id, "brand_id": brand_id, "brand": brand,
                "brand_fa": brand_fa, "model": model,
                "status": "simulator-only" if model_id in simulated else "catalog-only",
                "guide": f"devices/{brand_id}/{model_id}/README.md",
                "hardware_verified": False,
            })
    return rows

def get_capabilities():
    return [
        {"id": key, "name": name, "name_fa": name_fa, "status": status}
        for key, name, name_fa, status in CAPABILITIES
    ]
