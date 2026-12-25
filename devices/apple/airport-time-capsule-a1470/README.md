# Apple AIRPORT TIME CAPSULE A1470 — راهنمای مدل | Model Setup Guide

**Catalog ID:** `airport-time-capsule-a1470` · **Hardware/Firmware verified:** No / تأیید نشده  
**AHM compatibility:** Catalog guide only — no verified live-device adapter.

## فارسی

### معرفی و وضعیت سازگاری
این صفحه راهنمای مدل Apple AIRPORT TIME CAPSULE A1470 است. وجود مدل در کاتالوگ AHM Router Manager به معنی اتصال واقعی یا پشتیبانی از تمام نسخه‌های سخت‌افزاری نیست. آداپتور سخت‌افزاری تأییدشده برای این مدل ثبت نشده است.
دستگاه‌های Apple AirPort بسته به مدل می‌توانند روتر، ایستگاه Wi-Fi یا دستگاه دارای قابلیت پشتیبان‌گیری باشند. نقش و ابزار مدیریت دقیق را از راهنمای رسمی همین نسل بررسی کنید.

### پیش‌نیازها
- دستگاه و منبع تغذیه توصیه‌شده سازنده.
- کابل Ethernet و رایانه؛ Wi-Fi در صورت پشتیبانی.
- مرورگر یا ابزار رسمی مدیریت همان نسل.
- دسترسی مدیر مجاز و دفترچه دقیق مدل.

### راه‌اندازی اولیه
1. برچسب دستگاه را بررسی و مدل دقیق، Revision و ورودی برق را ثبت کنید. Serial، MAC و رمز را منتشر نکنید.
2. دستگاه را در محیط خشک و دارای تهویه قرار دهید.
3. آداپتور سازنده را وصل و دستگاه را روشن کنید.
4. با کابل Ethernet به شبکه محلی دستگاه متصل شوید. اگر Wi-Fi در دسترس است، SSID و رمز معتبر را از برچسب یا تنظیمات قبلی بردارید.
5. Default Gateway را پیدا کنید: در Windows فرمان `ipconfig` و در Linux فرمان `ip route`.
6. IP دروازه را در مرورگر وارد کنید. نشانی پیش‌فرض یکسانی برای همه نسخه‌ها فرض نکنید.
7. از ابزار رسمی AirPort Utility سازگار با نسل دستگاه استفاده کنید. در صورت عدم شناسایی، نسخه سیستم‌عامل و سازگاری ابزار را بررسی کنید؛ نشانی یا رمز دستگاه دیگر را امتحان نکنید.
8. رمز مدیر قوی و یکتا تعیین کنید. Firmware را فقط از منبع رسمی و مطابق مدل/منطقه به‌روزرسانی کنید.
9. پیش از هر تغییر، نسخه پشتیبان پیکربندی تهیه کنید.
10. ابتدا وضعیت اتصال را مشاهده کنید و از تغییر گزینه‌های ناشناخته بپرهیزید.

### تنظیمات پایه
- رمز مدیر و Wi-Fi را یکتا و قوی انتخاب کنید.
- رمزنگاری WPA2-AES یا WPA3 را در صورت پشتیبانی فعال کنید.
- مدیریت از راه دور را در صورت عدم نیاز خاموش کنید.
- پیش از تغییر IP/DHCP، شبکه موجود و دستگاه‌های ثابت را بررسی کنید.
- DMZ و UPnP را بدون نیاز روشن نکنید.
- از پشتیبان تنظیمات در محل امن نگهداری کنید.

### اجرای AHM Router Manager
1. Python 3.10+ نصب کنید.
2. مخزن را دریافت کنید.
3. در پوشه پروژه `python run.py` را اجرا کنید.
4. `http://127.0.0.1:8080` را باز کنید.
5. مدل را برای مشاهده کاتالوگ انتخاب کنید. اتصال واقعی AHM به این دستگاه پیاده‌سازی یا تأیید نشده است.

### عیب‌یابی
| مشکل | بررسی |
|---|---|
| ابزار دستگاه را پیدا نمی‌کند | اتصال LAN، Gateway، نسخه ابزار و سازگاری نسل دستگاه |
| پنل باز نمی‌شود | Default Gateway، VPN/Proxy و دفترچه دقیق مدل |
| Wi-Fi وجود ندارد | وضعیت WLAN، فاصله و باند پشتیبانی‌شده |
| ورود ناموفق است | دسترسی مدیر و روش بازیابی رسمی سازنده |
| قطع دسترسی پس از تغییر | اتصال کابلی و روش بازیابی رسمی؛ Reset آخرین راه |

### پیش‌نیاز پشتیبانی واقعی
Hardware Revision، نسخه Firmware، منطقه، مستندات رسمی مدیریت، دسترسی آزمایشی مجاز و تأیید مالک لازم است. اطلاعات محرمانه را از تصاویر برچسب حذف کنید. ابتدا فقط Read-only تست شود.

## English

### Overview and compatibility
This is a setup guide for Apple AIRPORT TIME CAPSULE A1470. A catalog entry does not imply live AHM connectivity or support for every hardware revision. No verified physical-device adapter is registered.
Apple AirPort devices may serve as routers, Wi-Fi base stations, or backup devices depending on model. Confirm the exact role and management utility in the official documentation for this generation.

### Prerequisites
- Device and manufacturer-specified power supply.
- Ethernet cable and computer; Wi-Fi if supported.
- Current browser or official management utility for this generation.
- Authorized administrator credentials and exact model manual.

### Initial setup
1. Check the label and record exact model, revision, and power input. Do not publish serial, MAC, or credentials.
2. Place the device in a dry, ventilated location.
3. Connect the specified power adapter and turn it on.
4. Connect through Ethernet. If Wi-Fi is available, use the valid SSID and password from the label or an existing authorized configuration.
5. Find the Default Gateway: Windows `ipconfig`; Linux `ip route`.
6. Open the gateway address in a browser. Do not assume one default address applies to all revisions.
7. Use the official AirPort Utility version compatible with this generation. If it is not detected, check operating-system and utility compatibility; do not try another device's credentials or address.
8. Set a unique strong administrator password. Update firmware only from an official source matching model and region.
9. Back up the configuration before making changes.
10. Inspect connection status first; avoid unfamiliar settings.

### Baseline configuration
- Use unique strong administrator and Wi-Fi passwords.
- Enable WPA2-AES or WPA3 where supported.
- Disable remote management unless needed.
- Check existing subnet and static devices before changing IP/DHCP.
- Avoid enabling DMZ or UPnP without a specific requirement.
- Store configuration backups securely.

### Run AHM Router Manager
1. Install Python 3.10+.
2. Download or clone the repository.
3. Run `python run.py` from the project directory.
4. Open `http://127.0.0.1:8080`.
5. Select the model to view its catalog page. Real AHM connectivity is not implemented or verified for this device.

### Troubleshooting
| Issue | Check |
|---|---|
| Utility cannot find device | LAN connection, gateway, utility version, generation compatibility |
| Admin page unavailable | Default Gateway, VPN/proxy, exact model manual |
| Wi-Fi unavailable | WLAN status, distance, supported band |
| Login fails | Authorized admin access and vendor recovery procedure |
| Access lost after changes | Wired connection and official recovery; reset only as a last resort |

### Evidence needed for real support
Hardware revision, firmware version, region, official management documentation, authorized test access, and owner permission. Redact sensitive label data. Start with read-only testing.

**AHMDEV · C-2026**