# Keenetic Hero 4G+ (KN-2311) | AHM Router Manager

**AHMDEV · C-2026**

## فارسی
این پوشه به مدل **Hero 4G+ (KN-2311)** از برند **Keenetic** اختصاص دارد و فایل آداپتور مستقل آن در `adapter.py` قرار گرفته است.

- وضعیت فعلی: کاتالوگ و شبیه‌ساز عمومی؛ اتصال سخت‌افزاری تأیید نشده است.
- `HARDWARE_VERIFIED = False`؛ این آداپتور هیچ ارتباط شبکه‌ای با مودم واقعی برقرار نمی‌کند.
- مسیر ورود، API مدیریتی و روش احراز هویت باید فقط از مستندات رسمی همین مدل و Firmware استخراج و بررسی شوند.
- برای استفاده فعلی، مدل را در شبیه‌ساز محلی انتخاب کنید. رمز واقعی مدیریت یا Wi-Fi را در شبیه‌ساز وارد نکنید.

### مسیر تکمیل اتصال واقعی
1. ثبت شماره دقیق Hardware Revision و نسخه Firmware.
2. بررسی مستندات رسمی سازنده برای روش مدیریت پشتیبانی‌شده.
3. پیاده‌سازی ابتدا به‌صورت read-only، با اعتبارسنجی مقصد و مدیریت امن نشست.
4. افزودن محافظت CSRF، حذف رمزها از گزارش‌ها، audit log و تست‌های منفی.
5. فعال‌سازی عملیات نوشتن فقط با تأیید صریح کاربر و پس از آزمایش روی سخت‌افزار مجاز.

## English
This directory contains a dedicated adapter entry for **Keenetic Hero 4G+ (KN-2311)**. The current implementation is a safe catalog stub only. It does not connect to or send commands to a physical router. Exact hardware revision, firmware, vendor documentation, authentication, and authorized testing are required before real-device support can be claimed.

**Status:** catalog-only · **Hardware verified:** No · **Copyright:** C-2026
