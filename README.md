# AHM Router Manager

**Local-first, multi-model router management console** · **C-2026** · **AHMDEV**

AHM Router Manager is an open-source local dashboard with a modular, model-specific adapter architecture. The current development milestone provides a hardware-free simulator for three Irancell model profiles.

> **Important compatibility notice:** FD-i40 B1, FD-i40 B2 and TF-i60 H1 currently run in **SIMULATOR mode only**. The project has not been physically tested with these devices. The simulator does not discover, connect to, read from, or change any real router.

## وضعیت پروژه | Project status

نسخه فعلی شامل داشبورد محلی، API شبیه‌ساز و پروفایل‌های مستقل برای سه مدل ایرانسل است. تمام مقادیر شبکه و دستگاه‌ها ساختگی هستند و تغییرات فقط در حافظه برنامه اعمال می‌شوند. هیچ پروتکل یا نشانی API تأییدنشده‌ای برای مودم واقعی جعل نشده است.

Current milestone includes a local dashboard, simulator API, and separate profiles for three Irancell models. All network/device values are synthetic; changes exist only in application memory. No unverified router endpoint or protocol is fabricated.

### Current Irancell profiles

| Model | Development status |
|---|---|
| Irancell FD-i40 B1 | Simulator only · hardware unverified |
| Irancell FD-i40 B2 | Simulator only · hardware unverified |
| Irancell TF-i60 H1 | Simulator only · hardware unverified |

### Dashboard areas

- Overview and simulated radio/network metrics
- Wi-Fi, guest Wi-Fi, SSID, security, band, channel and visibility
- LAN addressing, DHCP range and lease duration
- WAN mode, APN, roaming, network preference and DNS
- Connected-device list, traffic counters and simulated block/unblock
- Firewall, SPI, UPnP, DMZ and MAC-filter controls
- Parental-control domain list
- Port-forwarding rules
- Simulated SMS inbox
- System hostname, timezone, LEDs, scheduled reboot setting
- Simulated reboot/factory reset and event log
- Persian (RTL) and English (LTR) interface

All listed controls are simulator operations, not verified hardware functions.

## Run locally

Requirements: Python 3.10+; no third-party Python packages are required.

```bash
python run.py
```

Open http://127.0.0.1:8080

The server binds to loopback only. Do not expose this development simulator to a public network. All simulator state is volatile and resets when the process restarts.

## API

- `GET /api/health` — service and mode
- `GET /api/models` — available simulator profiles
- `GET /api/adapters` — registered adapter metadata
- `GET /api/state/{model-id}` — simulated model state
- `POST /api/action/{model-id}` — apply a simulator-only action

## Tests

```bash
python -m unittest discover -s tests -v
```

## Roadmap

1. Complete Irancell simulator UX, API contracts and offline tests for the three model profiles.
2. Add Hamrah-e Aval model profiles and simulator coverage.
3. Add TP-Link model profiles and simulator coverage.
4. Expand the unified catalog to other listed brands.
5. Implement real-device integrations only from reliable model/firmware-specific documentation, with clear capability status and authorization.
6. Hardware verification is a separate milestone; no device is marked hardware-verified without evidence.

## Capability status policy

- `simulated`: works only against local synthetic data.
- `documented`: protocol/API is supported by reliable documentation.
- `implemented`: adapter code exists for the documented interface.
- `verified`: tested against the exact model and firmware.
- `unsupported` / `unverified`: not available as a real-device feature.

## Security

Use only devices and networks you own or are authorized to administer. The simulator is loopback-only by default and stores no router credentials. Before any real-device write operation is introduced, the project must add authenticated access, secret handling, CSRF protection where applicable, explicit destructive-action confirmation, input validation, and audit logging.

See [SECURITY.md](SECURITY.md) and [docs/ADAPTERS.md](docs/ADAPTERS.md).

**Developer:** AHMDEV · **Copyright:** C-2026 · **License:** MIT
