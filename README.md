# AHM Router Manager

**Local-first router management dashboard** · **Version 1.0.0 (foundation)** · **C-2026**

AHM Router Manager is an open-source project for bringing supported routers into one local web dashboard. It uses a modular adapter architecture so device-specific integrations can be added without pretending every router exposes the same API.

> **Current status:** the first runnable foundation is available. The dashboard and local server work without external services. Router discovery, live device metrics, and configuration changes are not yet implemented. The OpenWrt adapter currently reports its integration status only; it does not change router settings.

## فارسی

**AHM Router Manager** یک پروژه متن‌باز و محلی برای مدیریت مودم‌ها و روترهای سازگار از طریق یک داشبورد وب یکپارچه است. معماری پروژه ماژولار است و برای هر برند، آداپتور جداگانه در نظر گرفته می‌شود.

> **وضعیت فعلی:** زیرساخت اولیه قابل اجراست و داشبورد محلی نمایش داده می‌شود. شناسایی خودکار روتر، دریافت آمار زنده و تغییر تنظیمات روتر هنوز پیاده‌سازی نشده‌اند. آداپتور OpenWrt در این نسخه فقط وضعیت یکپارچه‌سازی را اعلام می‌کند و تنظیمات روتر را تغییر نمی‌دهد.

## Features in this foundation

- Local HTTP dashboard; no cloud account or telemetry.
- Modular adapter registry.
- Initial OpenWrt adapter scaffold.
- Health endpoint and automated unit tests.
- No router passwords stored and no configuration changes performed.

## Requirements

- Python 3.10 or newer
- A computer on the same trusted local network as the router (for future integrations)

## Run

```bash
python run.py
```

Open **http://127.0.0.1:8080** on the same computer.

To make the dashboard reachable from other devices on your home LAN, set `AHM_HOST=0.0.0.0` before running. Only do this on a trusted private network. The current foundation has no login system, so do not expose it to the public internet or forward port 8080 on your router.

Windows PowerShell:

```powershell
$env:AHM_HOST="0.0.0.0"
python run.py
```

Linux/macOS:

```bash
AHM_HOST=0.0.0.0 python run.py
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Architecture

```text
src/ahm_router_manager/
  server.py                 Local HTTP server and API
  core/registry.py          Adapter registry
  adapters/base.py          Adapter contract
  adapters/openwrt.py       OpenWrt integration scaffold
  static/                   Dashboard assets
tests/                      Standard-library unit tests
docs/                       Security and adapter documentation
```

## Compatibility

A router is supported only after its exact model, firmware, authentication flow, and documented management API have been tested. Brand names alone do not guarantee compatibility. The first planned integration target is OpenWrt. Other vendors will be added only through documented and authorized interfaces.

## Security

- Use only on networks and devices you own or are authorized to administer.
- Never commit router credentials, tokens, private keys, or personal network data.
- Do not expose this initial unauthenticated dashboard to the internet.
- Configuration-changing operations will require authentication, CSRF protection, explicit confirmation, and audit logging before they are introduced.

See [SECURITY.md](SECURITY.md) and [adapter guide](docs/ADAPTERS.md).

## Project

- Developer: **AHMDEV**
- Copyright: **C-2026**
- License: [MIT](LICENSE)

Contributions and tested device reports are welcome. Please include exact model and firmware versions, with secrets removed.
