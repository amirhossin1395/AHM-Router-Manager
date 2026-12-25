# Nokia FastMile Gateway 4 — راهنمای مدل | Model Setup Guide

**Catalog ID:** `fastmile-gateway-4` · **Status:** Catalog-only · **Hardware/Firmware verified:** No  
**AHM compatibility:** Documentation only. No verified live-device adapter exists.

## مشخصات و منبع | Identification and source
Indoor 5G fixed-wireless gateway with Wi-Fi 7, announced by Nokia on 20 March 2025.
منبع رسمی سازنده: https://www.nokia.com/newsroom/nokia-launches-fastmile-gateway-4-enhancing-its-wi-fi-7-enabled-fwa-portfolio/

## فارسی

### وضعیت سازگاری
این صفحه فقط راهنمای کاتالوگ است. AHM Router Manager در حال حاضر به این دستگاه متصل نمی‌شود و هیچ تنظیمی را روی مودم/روتر واقعی تغییر نمی‌دهد. نسخه سخت‌افزاری، منطقه فروش و Firmware ممکن است روی امکانات و مسیر منوها اثر بگذارند؛ دفترچه رسمی همان نسخه را ملاک قرار دهید.

### راه‌اندازی امن
1. برچسب دستگاه را بررسی و مدل دقیق، Hardware Revision و ورودی برق را یادداشت کنید. Serial، MAC، IMEI و رمزها را منتشر نکنید.
2. دستگاه را با آداپتور اصلی و در محل دارای تهویه روشن کنید.
3. رایانه را با کابل به LAN متصل کنید؛ در صورت نیاز از Wi-Fi درج‌شده روی برچسب استفاده کنید.
4. Default Gateway را پیدا کنید: در Windows فرمان `ipconfig` و در Linux فرمان `ip route`.
5. نشانی Gateway را در مرورگر باز و با حساب مدیر مجاز خود وارد شوید. نشانی و رمز پیش‌فرض را حدس نزنید.
6. رمز مدیر و Wi-Fi را به رمزهای یکتا و قوی تغییر دهید؛ WPA2-AES یا WPA3 را در صورت پشتیبانی فعال کنید.
7. Firmware را فقط از صفحه رسمی و مطابق مدل، Revision و منطقه دریافت کنید.
8. پیش از تغییر تنظیمات، از پیکربندی پشتیبان تهیه کنید. مدیریت از راه دور، DMZ و UPnP را بدون نیاز روشن نکنید.

### اجرای AHM Router Manager
Python 3.10+ نصب کنید، مخزن را دریافت کنید و در پوشه پروژه `python run.py` را اجرا کنید. سپس `http://127.0.0.1:8080` را باز کنید. انتخاب این مدل فقط راهنمای آن را نمایش می‌دهد؛ اتصال واقعی برقرار نمی‌شود.

### عیب‌یابی
- پنل باز نمی‌شود: کابل، DHCP، Default Gateway و دفترچه همان Revision را بررسی کنید.
- اینترنت قطع است: وضعیت WAN، سرویس ISP و تنظیمات رسمی ارائه‌دهنده را بررسی کنید.
- Wi-Fi در دسترس نیست: WLAN، باند سازگار و فاصله را بررسی کنید.
- ورود ناموفق است: از روند بازیابی رسمی سازنده و مدیر مجاز کمک بگیرید؛ رمز را حدس نزنید.
- پس از تغییرات دسترسی قطع شد: ابتدا LAN و روش بازیابی رسمی را امتحان کنید؛ Factory Reset آخرین راه است.

### شرایط پشتیبانی واقعی
برای ساخت آداپتور، مدل و Revision دقیق، Firmware، مستندات رسمی API/پروتکل، دستگاه آزمایشگاهی مجاز و آزمون امنیتی لازم است. تا آن زمان وضعیت این مدل Catalog-only باقی می‌ماند.

## English

### Compatibility
This is a catalog guide only. AHM Router Manager does not currently connect to this physical device or change its settings. Hardware revision, sales region, and firmware may change menus and capabilities; use the official manual for the exact unit.

### Safe setup
1. Check the label and record the exact model, hardware revision, and power input. Never publish serial, MAC, IMEI, or passwords.
2. Power the device with its original adapter in a ventilated location.
3. Connect a computer to LAN, or use the labeled Wi-Fi network if appropriate.
4. Find the Default Gateway with `ipconfig` on Windows or `ip route` on Linux.
5. Open the gateway address and sign in with authorized administrator credentials. Do not guess default addresses or passwords.
6. Set unique strong administrator and Wi-Fi passwords; use WPA2-AES or WPA3 where supported.
7. Download firmware only from the official vendor page for the exact model, revision, and region.
8. Back up the configuration before changes. Keep remote administration, DMZ, and UPnP disabled unless specifically required.

### Run AHM Router Manager
Install Python 3.10+, obtain the repository, run `python run.py`, and open `http://127.0.0.1:8080`. Selecting this model displays documentation only; it does not establish a live connection.

### Troubleshooting
- Admin page unavailable: check cable, DHCP, Default Gateway, and the exact revision manual.
- No internet: inspect WAN status, ISP service, and provider-approved settings.
- Wi-Fi unavailable: check WLAN state, supported band, and distance.
- Login failure: use the vendor's official recovery process and an authorized administrator; do not guess passwords.
- Access lost after changes: try wired access and official recovery first; factory reset is a last resort.

### Requirements for a real adapter
A verified adapter requires the exact model/revision, firmware, official API/protocol documentation, an authorized test device, and security testing. Until then, this entry remains Catalog-only.

**AHMDEV · C-2026**
