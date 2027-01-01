# Changelog

## 0.7.2 — 2027-01-01

- Merge upstream `DeKaN/ha-syncleo` `0.7.1` (HA 2026.12 native temperature API, `probatio` config flow, `local_push` / `should_poll = False`, broadcaster IPv4 fix, humidifier profiles, heater type 46 `hvac_action`, `pysyncleo==0.4.2` negative temperature parsing fix).
- Preserve the local full-handshake timeout and recovery patch (`custom_components/syncleo/transport.py`).
- Bump fork release version to `0.7.2` to avoid colliding with the fork's existing `v0.7.1` release (which was based on upstream `0.7.0`).

## 0.7.1 — 2026-11-14

- Publish a complete Marketplace/HACS ZIP release of the Lepi4 fork.
- Preserve the full-handshake timeout and recovery fix on top of upstream 0.7.0.
- Point fork documentation, installation badges and issue links to Lepi4.
- Validate release versions, package contents and SHA-256 before publishing.

See [release notes](docs/releases/0.7.1.md) for installation and validation limits.
