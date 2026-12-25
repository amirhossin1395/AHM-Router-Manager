# TP-Link ARCHER MR600 — راهنمای مدل | Model Setup Guide

**Catalog ID:** `archer-mr600` · **Hardware/Firmware verified:** No / تأیید نشده  
**AHM compatibility:** Catalog guide only — no verified live-device adapter.

## فارسی

### معرفی و وضعیت سازگاری
این صفحه برای راه‌اندازی امن و مستندسازی مدل TP-Link ARCHER MR600 است. وجود مدل در کاتالوگ به معنی اتصال واقعی AHM یا پشتیبانی از همه نسخه‌های سخت‌افزاری و Firmware نیست. برای این مدل هنوز آداپتور سخت‌افزاری تأییدشده در AHM ثبت نشده است.
این مدل ممکن است با Hardware Revision یا Firmware منطقه‌ای متفاوت عرضه شده باشد. نام منوها و نشانی پنل را از راهنمای رسمی همان نسخه بررسی کنید.

### پیش‌نیازها
- دستگاه و آداپتور برق اصلی مطابق برچسب.
- کابل Ethernet و رایانه؛ Wi-Fi در صورت وجود.
- مرورگر به‌روز و دسترسی مدیر مجاز.
- دفترچه و Firmware رسمی مطابق مدل، Revision و منطقه.

### راه‌اندازی اولیه
1. برچسب دستگاه را بخوانید؛ مدل، Hardware Revision و ورودی برق را ثبت کنید. Serial/MAC و اطلاعات محرمانه را عمومی نکنید.
2. دستگاه را در محیط خشک، خنک و دارای تهویه قرار دهید.
3. آداپتور اصلی را وصل کنید و دستگاه را روشن کنید.
4. رایانه را به LAN متصل کنید. برای مدل‌های بی‌سیم می‌توانید به SSID درج‌شده روی برچسب متصل شوید.
5. در رایانه مقدار Default Gateway را پیدا کنید: Windows: `ipconfig`؛ Linux: `ip route`.
6. IP دروازه را در مرورگر وارد کنید. IP پیش‌فرض ثابت برای همه Firmwareها فرض نشده است.
7. با نام کاربری/گذرواژه مدیر متعلق به خودتان وارد شوید. اگر نشانی یا اطلاعات ورود مشخص نیست، دفترچه رسمی همین Revision را ببینید.
8. رمز مدیر قوی و یکتا تعیین کنید. Firmware را فقط از وب‌سایت رسمی و مطابق منطقه و Revision نصب کنید.
9. پیش از تغییر تنظیمات، از پیکربندی پشتیبان تهیه کنید.
10. برای تست اولیه، فقط وضعیت WAN/LAN و Wi-Fi را مشاهده کنید؛ گزینه‌های ناشناخته را تغییر ندهید.

### تنظیمات پایه و ایمن
- Wi-Fi را با WPA2-AES یا WPA3 (در صورت پشتیبانی) و رمز یکتای حداقل ۱۲ کاراکتری ایمن کنید.
- مدیریت از راه دور را در صورت عدم نیاز خاموش نگه دارید.
- پیش از تغییر IP یا DHCP، آدرس دستگاه‌های ثابت را بررسی کنید.
- DMZ و UPnP را بدون نیاز روشن نکنید؛ فایروال را فعال نگه دارید.
- از فایل پشتیبان تنظیمات در محل امن نگهداری کنید.
- برای تنظیمات ISP از مقادیر رسمی ارائه‌دهنده اینترنت استفاده کنید.

### اجرای AHM Router Manager
1. Python 3.10+ نصب کنید.
2. مخزن را Clone یا دانلود کنید.
3. در پوشه پروژه `python run.py` را اجرا کنید.
4. `http://127.0.0.1:8080` را باز کنید.
5. مدل را برای مشاهده راهنمای کاتالوگ انتخاب کنید. این مدل در حال حاضر به AHM متصل نمی‌شود و تغییرات واقعی روی آن انجام نمی‌گیرد.

### عیب‌یابی
| مشکل | اقدام پیشنهادی |
|---|---|
| پنل باز نمی‌شود | کابل، DHCP، Default Gateway، VPN/Proxy و دفترچه Revision را بررسی کنید. |
| اینترنت قطع است | وضعیت WAN، کابل/سرویس ISP و تنظیمات رسمی ارائه‌دهنده را بررسی کنید. |
| Wi-Fi نمایش داده نمی‌شود | روشن‌بودن WLAN، باند سازگار و فاصله را بررسی کنید. |
| ورود ناموفق است | از مدیر مجاز و روند بازیابی رسمی سازنده کمک بگیرید؛ رمز را حدس نزنید. |
| تغییرات باعث قطع اتصال شد | اتصال LAN و روش بازیابی رسمی؛ Factory Reset فقط آخرین راه. |

### پیش‌نیاز افزودن آداپتور واقعی
مدل و Revision دقیق، Firmware و منطقه، مستندات رسمی API/پروتکل، محیط تست مجاز و تأیید مالک لازم است. آزمایش باید با Read-only آغاز شود و تا پیش از امنیت و آزمون کامل، قابلیت نوشتن فعال نشود.

## English

### Overview and compatibility
This page documents safe setup for TP-Link ARCHER MR600. A catalog entry does not imply live AHM connectivity or support for every hardware/firmware revision. No verified physical-device adapter is registered for this model.
Hardware revisions and regional firmware may differ. Consult the official guide for the exact revision and firmware.

### Prerequisites
- Device and manufacturer-specified power supply.
- Ethernet cable and computer; Wi-Fi if available.
- Current browser and authorized administrator credentials.
- Official manual and firmware matching model, revision, and region.

### Initial setup
1. Read the label and record the exact model, hardware revision, and power input. Do not publish serial/MAC or secrets.
2. Place the device in a dry, cool, ventilated area.
3. Connect the original power adapter and turn the device on.
4. Connect a computer to LAN. For wireless models, connect to the SSID printed on the label if applicable.
5. Find the Default Gateway: Windows `ipconfig`; Linux `ip route`.
6. Open that gateway IP in a browser. This guide does not assume a universal default address.
7. Sign in with your own authorized administrator credentials. If the address or login details are unknown, consult the official manual for this revision.
8. Set a unique strong administrator password. Install firmware only from the official source for the exact region and revision.
9. Back up the configuration before changing settings.
10. Initially inspect WAN/LAN and Wi-Fi status only; do not alter unfamiliar options.

### Secure baseline
- Use WPA2-AES or WPA3 where supported and a unique password of at least 12 characters.
- Disable remote administration unless required.
- Check static devices before changing IP/DHCP settings.
- Do not enable DMZ or UPnP without a specific need; keep the firewall enabled.
- Store configuration backups securely.
- Use ISP-provided values for internet service settings.

### Run AHM Router Manager
1. Install Python 3.10+.
2. Clone or download the repository.
3. Run `python run.py` in the project directory.
4. Open `http://127.0.0.1:8080`.
5. Select the model to view its catalog guide. This model is not connected to AHM; no real configuration changes are sent.

### Troubleshooting
| Issue | Recommended check |
|---|---|
| Admin page unavailable | Cable, DHCP, Default Gateway, VPN/proxy, revision manual |
| No internet | WAN status, cable/ISP service, official provider settings |
| Wi-Fi missing | WLAN enabled, supported band, distance |
| Login fails | Contact authorized administrator and follow official recovery; do not guess passwords |
| Lost access after changes | Wired access and vendor recovery; factory reset only as a last resort |

### Requirements for a real adapter
Exact model/revision, firmware and region, official API/protocol documentation, authorized test environment, and owner permission. Start with read-only testing; do not enable writes before security controls and full validation.

**AHMDEV · C-2026**