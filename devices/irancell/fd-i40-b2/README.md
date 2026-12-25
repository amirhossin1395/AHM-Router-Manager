# Irancell (ایرانسل) FD I40 B2 — راهنمای مدل | Model Setup Guide

**Catalog ID:** `fd-i40-b2` · **Hardware/Firmware verified:** No / تأیید نشده  
**AHM status:** Simulator profile only — no physical device connection is implemented.

## فارسی

### وضعیت پشتیبانی
این صفحه راهنمای مدل است؛ وجود نام دستگاه در کاتالوگ به معنی پشتیبانی سخت‌افزاری نیست. این مدل در AHM فقط شبیه‌ساز دارد. تمام مقادیر ساختگی‌اند و هیچ تغییری روی مودم واقعی انجام نمی‌شود.

### پیش‌نیازها
- دستگاه، آداپتور برق اصلی و کابل LAN یا Wi-Fi.
- رایانه/تلفن و مرورگر به‌روز.
- سیم‌کارت سازگار و فعال، اگر مدل سیم‌کارتی است.
- دسترسی مدیر مجاز و دفترچه رسمی دقیق Hardware Revision.

### راه‌اندازی اولیه مودم
1. برچسب دستگاه را بخوانید و مدل دقیق، Hardware Revision و ورودی برق را بررسی کنید. Serial، IMEI، MAC و رمزها را عمومی نکنید.
2. دستگاه را در محل دارای تهویه و پوشش شبکه مناسب قرار دهید.
3. اگر سیم‌کارت‌خور است، دستگاه را خاموش و سیم‌کارت سازگار را طبق جهت درج‌شده وارد کنید.
4. آداپتور توصیه‌شده سازنده را متصل کنید و تا پایدارشدن چراغ‌ها صبر کنید.
5. رایانه را با کابل LAN یا تلفن را با Wi-Fi خود دستگاه متصل کنید.
6. Default Gateway را از جزئیات اتصال پیدا کنید؛ در Windows فرمان `ipconfig` و در Linux فرمان `ip route` را اجرا کنید.
7. نشانی Gateway را در مرورگر وارد کنید. IP پیش‌فرض یکسانی برای همه Revisionها فرض نکنید.
8. با حساب مدیر مجاز وارد شوید. اگر صفحه باز نشد، دفترچه رسمی همان نسخه را ببینید؛ IP یا رمز را حدس نزنید.
9. رمز مدیر قوی و یکتا تعیین کنید. Firmware را فقط از منبع رسمی و مطابق مدل، Revision و منطقه نصب کنید.
10. پیش از تغییر تنظیمات، از پیکربندی پشتیبان بگیرید (در صورت پشتیبانی دستگاه).

### تنظیمات پایه
- Wi-Fi را با WPA2-AES یا WPA3 (در صورت پشتیبانی) و گذرواژه یکتای حداقل ۱۲ کاراکتری ایمن کنید.
- شبکه مهمان را در صورت نیاز و با جداسازی از شبکه اصلی فعال کنید.
- پیش از تغییر LAN/DHCP، آدرس دستگاه‌های ثابت را بررسی کنید.
- APN را فقط از پشتیبانی رسمی Irancell (ایرانسل) دریافت کنید؛ APN حدسی وارد نکنید.
- مدیریت از راه دور، DMZ و UPnP را بدون نیاز مشخص فعال نکنید.
- نسخه پشتیبان تنظیمات را در محل امن نگه دارید.

### راه‌اندازی AHM Router Manager
1. Python 3.10 یا جدیدتر نصب کنید.
2. مخزن را دریافت کنید و وارد پوشه پروژه شوید.
3. اجرا کنید: `python run.py`
4. مرورگر را به `http://127.0.0.1:8080` باز کنید.
5. مدل را از فهرست انتخاب کنید. وضعیت Simulator یعنی فقط داده ساختگی؛ اتصال به مودم واقعی وجود ندارد.
6. تغییرات شبیه‌ساز در حافظه‌اند و با بستن برنامه پاک می‌شوند.

### عیب‌یابی
| مشکل | بررسی |
|---|---|
| پنل باز نمی‌شود | Wi-Fi/LAN، Default Gateway، VPN/Proxy و دفترچه همان Revision |
| اینترنت ندارید | چراغ شبکه/SIM، پوشش، اعتبار سرویس و APN رسمی |
| Wi-Fi دیده نمی‌شود | روشن‌بودن WLAN، باند سازگار، فاصله و اتصال LAN |
| رمز ورود رد می‌شود | از مدیر مجاز و روش بازیابی رسمی کمک بگیرید؛ رمز را حدس نزنید |
| پس از تغییرات قطع شدید | اتصال کابلی و روش بازیابی سازنده؛ Reset فقط آخرین راه |

### اطلاعات لازم برای پشتیبانی واقعی AHM
Hardware Revision، نسخه Firmware، منطقه عرضه، مستندات رسمی API و اجازه مالک برای آزمایش. عکس برچسب باید Serial/IMEI/MAC را پوشانده باشد. آزمایش باید با عملیات Read-only آغاز شود.

## English

### Compatibility status
This is a model guide, not proof of hardware support. This model currently has a simulator profile only. All displayed values are synthetic; no physical router is contacted.

### Prerequisites
- The router and manufacturer-specified power adapter.
- Ethernet cable or the router's Wi-Fi, plus an up-to-date computer/phone.
- A compatible active SIM if this is a cellular model.
- Authorized administrator access and the exact hardware-revision manual.

### Initial setup
1. Read the label and confirm the exact model, hardware revision, and power input. Never publish serial, IMEI, MAC, or credentials.
2. Place the device in a ventilated location with suitable signal coverage.
3. If applicable, power off the router and insert a compatible SIM in the indicated orientation.
4. Connect the specified power adapter and wait for status LEDs to stabilize.
5. Connect over Ethernet or the device's Wi-Fi.
6. Find the **Default Gateway**. Run `ipconfig` on Windows or `ip route` on Linux.
7. Open that gateway address in a browser. Do not assume one default IP works across all revisions.
8. Sign in with authorized administrator credentials. If unavailable, consult the official manual; do not guess IPs or passwords.
9. Set a unique strong administrator password. Install firmware only from an official source matching model, revision, and region.
10. Back up the configuration before making changes, if supported.

### Baseline configuration
- Use WPA2-AES or WPA3 where available and a unique Wi-Fi password of at least 12 characters.
- Enable an isolated guest network if required and supported.
- Check static devices before changing LAN/DHCP ranges.
- Obtain APN settings only from official Irancell (ایرانسل) support; never guess.
- Keep remote administration, DMZ, and UPnP disabled unless specifically required.
- Store configuration backups securely.

### Run AHM Router Manager
1. Install Python 3.10 or later.
2. Clone/download the repository and open its project directory.
3. Run `python run.py`.
4. Browse to `http://127.0.0.1:8080`.
5. Select this model. A Simulator label means synthetic data only; no physical router connection exists.
6. Simulator changes are in-memory and disappear when the app exits.

### Troubleshooting
| Issue | Checks |
|---|---|
| Admin page unavailable | Wi-Fi/Ethernet, Default Gateway, VPN/proxy, exact revision manual |
| No internet | SIM/network LEDs, coverage, account status, official APN |
| Wi-Fi not visible | WLAN enabled, supported band, distance; test Ethernet |
| Login rejected | Contact authorized administrator and follow official recovery; do not guess passwords |
| Lost access after changes | Wired connection and vendor recovery procedure; reset only as a last resort |

### Evidence required for a real AHM adapter
Exact hardware revision, firmware version, region, official API documentation, and owner authorization. Redact serial/IMEI/MAC from label photos. Begin testing with read-only operations.

**AHMDEV · C-2026**