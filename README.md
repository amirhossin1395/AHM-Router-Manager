# AHM Router Manager

AHM Router Manager is an open-source, local-first router management project by **AHMDEV**.

## Current development status

- 31 brands and 93 catalogued models.
- 93 model-specific adapter entry files; most are catalog profiles rather than live hardware drivers.
- Simulator support is separate from physical-device compatibility.
- Four protocol integrations: MikroTik RouterOS REST, OpenWrt ubus JSON-RPC, FRITZ!Box TR-064 discovery, and the UniFi Network integration API.
- MikroTik live writes currently cover router identity, DNS, NAT port-forward creation, IPv4 client-to-WAN firewall blocking, simple-queue QoS creation, DHCP static reservations and WireGuard peer provisioning on an existing interface. OpenWrt supports Wi-Fi SSID/passphrase, the existing LAN DHCP range, IPv4 WAN firewall blocking, NAT port forwards and static DHCP reservations through UCI with rollback-enabled apply. FRITZ!Box and UniFi remain read-only.
- Manufacturer-published hardware profiles cover 79 models, plus one operator-sourced Irancell FD-i40 B2 profile; 13 catalog records remain explicitly marked not researched.
- No physical router model/firmware combination has been certified by this project.

## Run

```bash
python run.py
```

Open the local address printed by the application (default: `http://127.0.0.1:8080`).

## Live protocol connections

The protocol workspace supports live reads. MikroTik writes use allow-listed operations and a server-side 90-second single-use preview token, exact target/payload binding, stale-state re-read, separate confirmation, and post-write read-back. OpenWrt UCI writes use rollback-enabled apply and confirm only after read-back. The old direct write endpoint is disabled. Do not treat other simulator controls as physical-device controls.

- **MikroTik:** RouterOS v7 REST over HTTPS; dedicated least-privilege REST/API user.
- **OpenWrt:** ubus JSON-RPC over HTTPS; guarded UCI writes for existing Wi-Fi/LAN DHCP settings plus IPv4 firewall block rules, NAT redirects and static DHCP host entries.
- **FRITZ!Box:** local TR-064 service discovery; current adapter does not invoke SOAP mutations.
- **UniFi:** Network integration API; current adapter is read-only.

See [hardware research API](docs/CAPABILITY-MATRIX.md#hardware-research-status--وضعیت-پژوهش-سختافزار), [adapter architecture](docs/ADAPTERS.md), [capability matrix](docs/CAPABILITY-MATRIX.md), and the [live configuration management roadmap](docs/WRITE-ROADMAP.md).

## Safety

The server binds to loopback only. POST requests require a matching loopback Origin and Host, JSON framing is bounded, protocol operations are allow-listed, redirects are disabled, and TLS verification is enabled by default for HTTPS.

No generic write operation is exposed. Never expose the management server to the public internet or enter router credentials on an untrusted computer. A protocol implementation does not certify any model/firmware combination. A successful API response is not a substitute for reading back and verifying the effective configuration.

---

# مدیریت مودم و روتر AHM

این پروژه متن‌باز و محلی توسط **AHMDEV** توسعه داده می‌شود.

## وضعیت فعلی توسعه

- ۳۱ برند و ۹۳ مدل در کاتالوگ.
- ۹۳ فایل ورودی آداپتور اختصاصی؛ بیشتر آن‌ها پروفایل کاتالوگ هستند، نه درایور اتصال زنده.
- شبیه‌ساز از سازگاری سخت‌افزاری واقعی جداست.
- چهار اتصال پروتکلی: MikroTik RouterOS REST، رابط ubus در OpenWrt، کشف TR-064 در FRITZ!Box و API رسمی UniFi Network.
- نوشتن زنده در MikroTik شامل تغییر نام، DNS، ساخت Port Forward، ساخت Simple Queue برای QoS و رزرو IP ثابت DHCP است. OpenWrt نیز تغییر SSID/گذرواژه Wi-Fi و محدوده DHCP شبکه LAN را با UCI و rollback فعال پشتیبانی می‌کند. FRITZ!Box و UniFi هنوز فقط‌خواندنی هستند.
- برای ۴۱ مدل، مشخصات منتشرشده سازنده گردآوری شده و ۵۲ مدل دیگر صریحاً «بررسی‌نشده» هستند.
- هیچ ترکیب مدل/نسخه Firmware مودم فیزیکی هنوز توسط این پروژه تأیید نشده است.

## اجرا

```bash
python run.py
```

نشانی محلی نمایش‌داده‌شده در ترمینال را باز کنید (پیش‌فرض: `http://127.0.0.1:8080`).

## اتصال‌های پروتکلی زنده

فضای پروتکل‌ها خواندن زنده و تعدادی عملیات نوشتن محدود و allow-list شده دارد. تمام عملیات نوشتن از پیش‌نمایش یک‌بارمصرف، تأیید جداگانه و بررسی read-back استفاده می‌کنند. سایر کنترل‌های شبیه‌ساز را کنترل مودم فیزیکی تلقی نکنید.

- **MikroTik:** رابط REST نسخه RouterOS 7 از طریق HTTPS و حساب REST/API با حداقل مجوز.
- **OpenWrt:** رابط ubus JSON-RPC از طریق HTTPS؛ تغییر Wi-Fi و محدوده DHCP LAN از مسیر UCI با rollback فعال.
- **FRITZ!Box:** کشف سرویس‌های محلی TR-064؛ آداپتور فعلی عملیات تغییردهنده SOAP اجرا نمی‌کند.
- **UniFi:** رابط Network Integration API؛ آداپتور فعلی فقط‌خواندنی است.

برای جزئیات به [مستندات آداپتورها](docs/ADAPTERS.md)، [ماتریس قابلیت‌ها](docs/CAPABILITY-MATRIX.md) و [نقشه راه مدیریت واقعی تنظیمات](docs/WRITE-ROADMAP.md) مراجعه کنید.

## امنیت

سرور فقط روی loopback اجرا می‌شود. درخواست‌های POST به Origin و Host محلی همسان نیاز دارند؛ اندازه و قالب JSON محدود است؛ عملیات پروتکل allow-list شده‌اند؛ تغییر مسیر HTTP دنبال نمی‌شود و بررسی گواهی TLS برای HTTPS به‌صورت پیش‌فرض فعال است.

هیچ عملیات نوشتن عمومی و نامحدودی ارائه نمی‌شود. سرور مدیریت را در اینترنت عمومی منتشر نکنید و رمز مودم را روی رایانه نامطمئن وارد نکنید. پیاده‌سازی یک پروتکل به معنی تأیید سازگاری هیچ مدل یا نسخه Firmware نیست. پاسخ موفق API جایگزین خواندن مجدد و بررسی تنظیمات اعمال‌شده نمی‌شود.

**AHMDEV · C-2026**
