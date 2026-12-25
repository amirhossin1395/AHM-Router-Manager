# AHM Router Manager

AHM Router Manager is an open-source, local-first router management project by **AHMDEV**.

## Current development status

- 31 brands and 93 catalogued models.
- 93 model-specific adapter entry files; most are catalog profiles rather than live hardware drivers.
- Simulator support is separate from physical-device compatibility.
- Four protocol-level integrations (three read-only; RouterOS also has two narrowly allow-listed writes for router identity and DNS): MikroTik RouterOS REST, OpenWrt ubus JSON-RPC, FRITZ!Box TR-064 discovery, and the UniFi Network integration API.
- No physical router model/firmware combination has been certified by this project.

## Run

```bash
python run.py
```

Open the local address printed by the application (default: `http://127.0.0.1:8080`).

## Live read connections

Open **Live connection (read-only)** in the dashboard. Select the matching protocol, enter the router's private/local address, and use a least-privilege credential where required. Credentials are transient request values and are not saved by AHM.

- **MikroTik:** RouterOS v7 REST over HTTPS; dedicated read/API user.
- **OpenWrt:** ubus JSON-RPC over HTTPS; endpoint and read ACL required.
- **FRITZ!Box:** local TR-064 discovery on port 49000; no SOAP actions or configuration changes.
- **UniFi:** Network integration API; local API key and Site ID for device/client queries.

See [adapter architecture, API and safety details](docs/ADAPTERS.md).

## Safety

The server binds to loopback only. POST requests require a matching loopback Origin and Host, JSON framing is bounded, protocol operations are allow-listed, redirects are disabled, and TLS verification is enabled by default. DNS hostnames have a DNS-rebinding limitation; a literal private router IP is the strongest target choice.

No write operations to physical routers are implemented. Simulator changes affect only synthetic in-memory state. Never expose the management server to the public internet or enter router credentials on an untrusted computer.

---

# مدیریت مودم و روتر AHM

این پروژه متن‌باز و محلی توسط **AHMDEV** توسعه داده می‌شود.

## وضعیت فعلی

- ۳۱ برند و ۹۳ مدل در کاتالوگ.
- ۹۳ فایل ورودی آداپتور اختصاصی؛ بیشتر آن‌ها پروفایل کاتالوگ هستند، نه درایور اتصال زنده.
- شبیه‌ساز از سازگاری سخت‌افزاری واقعی جداست.
- چهار اتصال پروتکلی فقط‌خواندنی: MikroTik RouterOS REST، رابط ubus در OpenWrt، کشف TR-064 در FRITZ!Box و API رسمی UniFi Network.
- هیچ ترکیب مدل/نسخه Firmware مودم فیزیکی هنوز توسط این پروژه تأیید نشده است.

## اجرا

```bash
python run.py
```

نشانی محلی نمایش‌داده‌شده در ترمینال را باز کنید (پیش‌فرض: `http://127.0.0.1:8080`).

## اتصال زنده فقط‌خواندنی

در پنل **Live connection (read-only)** پروتکل مناسب را انتخاب کنید، نشانی خصوصی/محلی روتر را وارد کنید و در صورت نیاز از حساب کم‌دسترسی استفاده کنید. اطلاعات ورود فقط برای همان درخواست استفاده می‌شوند و توسط AHM ذخیره نمی‌شوند.

- **MikroTik:** رابط REST نسخه RouterOS 7 از طریق HTTPS و حساب اختصاصی read/API.
- **OpenWrt:** رابط ubus JSON-RPC از طریق HTTPS همراه با مجوزهای خواندن.
- **FRITZ!Box:** کشف محلی TR-064 روی پورت ۴۹۰۰۰؛ هیچ عملیات SOAP یا تغییر تنظیماتی انجام نمی‌شود.
- **UniFi:** رابط Network Integration API؛ برای فهرست دستگاه‌ها و کاربران به API Key محلی و Site ID نیاز است.

جزئیات در [مستندات آداپتورها و امنیت](docs/ADAPTERS.md) قرار دارد.

## امنیت

سرور فقط روی loopback اجرا می‌شود. درخواست‌های POST به Origin و Host محلی همسان نیاز دارند؛ اندازه و قالب JSON محدود است؛ عملیات پروتکل allow-list شده‌اند؛ تغییر تنظیمات مودم واقعی وجود ندارد؛ تغییر مسیر HTTP دنبال نمی‌شود و بررسی گواهی TLS به‌صورت پیش‌فرض فعال است. نام میزبان DNS محدودیت احتمال تغییر پاسخ DNS دارد؛ استفاده از IP خصوصی خود روتر مطمئن‌تر است.

تغییرات شبیه‌ساز فقط روی داده‌های ساختگی و حافظه‌ای اثر می‌گذارند. سرور مدیریت را در اینترنت عمومی منتشر نکنید و رمز مودم را روی رایانه نامطمئن وارد نکنید.

**AHMDEV · C-2026**
