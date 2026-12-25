# Router Adapter Guide

## Purpose

Each adapter represents one documented router-management interface. An adapter must declare its supported models, firmware versions, authentication requirements, and implemented capabilities.

## Required implementation rules

1. Use only documented interfaces and authorized credentials.
2. Never attempt default-password guessing, brute force, or authentication bypass.
3. Do not store credentials in source files or logs.
4. Validate every target and restrict requests to explicitly configured private-network addresses.
5. Start with read-only operations. Add write operations only after authentication, CSRF protection, confirmation, and audit logging are implemented.
6. Return clear unsupported/incompatible errors rather than guessing device behavior.

## OpenWrt

The current `OpenWrtAdapter` is a scaffold only. It makes no network requests and does not claim that a router is connected. A future integration should target a documented and authenticated OpenWrt interface and be tested against named firmware versions.

## Adding an adapter

Implement `RouterAdapter`, provide a stable lowercase `key`, and return an `AdapterInfo` record. Register it in `default_registry()` and add unit tests. Do not advertise a capability until it is implemented and tested.
