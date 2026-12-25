# AHM Router Manager

AHM Router Manager is a local-first, open-source router management project by **AHMDEV**.

## Current development status

- 31 brands and 93 catalogued models.
- 93 model-specific adapter entry files.
- Safe simulator for catalogued models.
- Four protocol-level read-only integrations: MikroTik RouterOS REST, OpenWrt ubus, FRITZ!Box TR-064 discovery, and the official UniFi Network API.
- A live protocol panel is integrated into the local dashboard. It supports explicit read operations only; no router configuration writes are exposed.
- No physical router has been certified by this project. A successful API response is not a hardware/firmware verification.

## Run

```bash
python run.py
```

Open the local address printed by the application (default: `http://127.0.0.1:8080`).

## Live connections

Open **Live connection (read-only)** in the dashboard. Select the matching protocol, enter the router's private/local address, and provide a least-privilege credential where required. Credentials are used for that request only and are not saved by AHM.

- MikroTik: RouterOS v7 REST over HTTPS; use a dedicated read-only REST user.
- OpenWrt: ubus JSON-RPC over HTTPS; requires the endpoint and read ACLs.
- FRITZ!Box: local TR-064 discovery on port 49000; no login or configuration change is attempted.
- UniFi: local Network integration API; requires a supported Network application and API key.

See [adapter architecture, API and safety details](docs/ADAPTERS.md).

## Safety

The server binds to loopback only. Live requests are same-origin, read-only and restricted to private/local destinations. HTTPS certificate verification is enabled by default. Never expose the management server to the public internet or enter router credentials on an untrusted computer.

---

# مدیریت مودم و روتر AHM

این پروژه متن‌باز و محلی توسط **AHMDEV** توسعه داده می‌شود.

## وضعیت توسعه

- ۳۱ برند و ۹۳ مدل در کاتالوگ.
- ۹۳ فایل ورودی آداپتور اختصاصی مدل.
- شبیه‌ساز برای مدل‌های کاتالوگ‌شده.
- چهار اتصال پروتکلی فقط‌خواندنی: MikroTik RouterOS REST، رابط ubus در OpenWrt، کشف TR-064 در FRITZ!Box و API رسمی UniFi Network.
- پنل اتصال زنده به داشبورد اضافه شده است؛ فقط عملیات خواندن اطلاعات وجود دارد و هیچ تغییری روی تنظیمات روتر اعمال نمی‌شود.
- تاکنون هیچ مودم فیزیکی توسط این پروژه تأیید سخت‌افزاری نشده است. پاسخ موفق API به معنی تأیید مدل یا Firmware نیست.

## اجرا

```bash
python run.py
```

نشانی محلی نمایش‌داده‌شده در ترمینال را باز کنید (پیش‌فرض: `http://127.0.0.1:8080`).

## اتصال زنده

در پنل **اتصال واقعی (فقط خواندن)** پروتکل مناسب را انتخاب کنید، آدرس خصوصی/محلی روتر را وارد کنید و در صورت نیاز اطلاعات حساب کم‌دسترسی را بدهید. AHM اطلاعات ورود را فقط برای همان درخواست استفاده می‌کند و ذخیره نمی‌کند.

- MikroTik: رابط REST نسخه RouterOS 7 از طریق HTTPS؛ حساب اختصاصی فقط‌خواندنی بسازید.
- OpenWrt: رابط ubus JSON-RPC از طریق HTTPS؛ به endpoint و مجوزهای خواندن نیاز دارد.
- FRITZ!Box: شناسایی محلی TR-064 روی پورت ۴۹۰۰۰؛ ورود به حساب یا تغییر تنظیمات انجام نمی‌شود.
- UniFi: API یکپارچه‌سازی محلی Network؛ به نسخه پشتیبانی‌شده و API Key نیاز دارد.

جزئیات در [مستندات آداپتورها و امنیت](docs/ADAPTERS.md) قرار دارد.

## امنیت

سرور فقط روی loopback اجرا می‌شود. درخواست‌های زنده فقط‌خواندنی، هم‌مبدأ و محدود به مقصدهای خصوصی/محلی هستند. بررسی گواهی HTTPS به‌صورت پیش‌فرض فعال است. سرور مدیریت را در اینترنت عمومی منتشر نکنید و رمز روتر را روی رایانه نامطمئن وارد نکنید.

**AHMDEV · C-2026**
