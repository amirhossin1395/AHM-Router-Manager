# AHM Router Manager

AHM Router Manager is a local-first, open-source router management project by **AHMDEV**.

## Current development status

- 31 brands and 93 catalogued models.
- 93 model-specific adapter entry files.
- Safe simulator for catalogued models.
- Four protocol-level read-only integrations: MikroTik RouterOS REST, OpenWrt ubus, FRITZ!Box TR-064 discovery, and the official UniFi Network API.
- No physical router has been tested by this project. Protocol implementation does not mean every model/firmware is compatible.

## Safety

Real-device adapters are opt-in and separate from the simulator. They accept only private/local router targets, use bounded timeouts, and expose read-only operations. HTTPS certificate verification is enabled by default. Never expose the local management server to the public internet or enter router administrator credentials into an untrusted machine.

See [adapter architecture and protocol requirements](docs/ADAPTERS.md) for details.

## Run

```bash
python run.py
```

Open the local address printed by the application.

---

# مدیریت مودم و روتر AHM

این پروژه متن‌باز و محلی توسط **AHMDEV** توسعه داده می‌شود.

## وضعیت فعلی

- ۳۱ برند و ۹۳ مدل در کاتالوگ.
- ۹۳ فایل ورودی آداپتور اختصاصی مدل.
- شبیه‌ساز امن برای مدل‌های کاتالوگ‌شده.
- چهار اتصال پروتکلی فقط‌خواندنی: MikroTik RouterOS REST، رابط ubus در OpenWrt، کشف سرویس TR-064 در FRITZ!Box و API رسمی UniFi Network.
- تاکنون هیچ مودم فیزیکی توسط این پروژه آزمایش نشده است؛ پیاده‌سازی پروتکل به معنی سازگاری قطعی تمام مدل‌ها و Firmwareها نیست.

## امنیت

آداپتورهای واقعی به‌صورت اختیاری و جدا از شبیه‌ساز اجرا می‌شوند. مقصد باید شبکه خصوصی/محلی باشد و عملیات پیاده‌سازی‌شده فقط‌خواندنی هستند. اعتبارسنجی گواهی HTTPS به‌طور پیش‌فرض فعال است. سرور مدیریت محلی را در اینترنت عمومی منتشر نکنید و رمز مدیر مودم را در دستگاه نامطمئن وارد نکنید.

جزئیات در [مستندات معماری آداپتورها](docs/ADAPTERS.md) آمده است.

**AHMDEV · C-2026**
