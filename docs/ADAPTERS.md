# Model adapter architecture | معماری آداپتور مدل‌ها

## Current implementation status

- 93 model-specific adapter source files are stored under `devices/<brand>/<model>/adapter.py`.
- The registry dynamically loads all 93 entries and exposes them through `GET /api/adapters` and `GET /api/adapter/<model-id>`.
- The three Irancell model entries inherit their dedicated simulator adapter profile.
- The other 90 entries are catalog-only safe stubs. Their `connect()` method intentionally raises `NotImplementedError`.
- No model-specific adapter performs physical network I/O. All report hardware as unverified.

## Adding real support safely

A model can move beyond catalog-only only after its exact hardware revision and firmware are recorded, vendor-supported management interfaces are documented, and authorized read-only tests pass. Never guess login routes, endpoints, credentials, or undocumented protocols. Add target allow-listing, authenticated session handling, CSRF defenses, secret redaction, audit logging, capability negotiation, timeouts, and tests before enabling writes.

## Registry API

- `GET /api/adapters`: list all loaded adapter metadata.
- `GET /api/adapter/<model-id>`: inspect one model adapter.
- `GET /api/catalog`: model and source-file locations.
- `GET /api/capabilities`: dashboard capability statuses.

The presence of a model folder or adapter file is not proof of device compatibility.
