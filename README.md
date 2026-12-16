# Duke Alarm Reset — v0.2.0 development preview

Independent diagnostic companion for FreePoint Duke / Micronova W003_A01. **Read-only. This preview cannot reset or start the stove.** It does not modify Agua IOT or send register, cloud, MQTT, or other commands to the appliance.

## HACS (custom repository, preview)

Once this branch is merged to the default branch, open HACS → Custom repositories, add `https://github.com/lukebwines/Duke-Alarm-Reset` as an Integration, then download and restart Home Assistant. The HACS installation itself has not yet been validated. Do not remove your existing Agua IOT integration. This project is not listed in the default HACS catalog.

## Manual installation in Home Assistant

1. Download the development branch ZIP from GitHub.
2. Copy the folder `custom_components/duke_alarm_reset` into Home Assistant's `/config/custom_components/` directory.
3. Restart Home Assistant, then open Settings → Devices & services → Add integration.
4. Search for **Duke Alarm Reset – Diagnostics**.
5. Select the existing Agua IOT alarm sensor and, optionally, the existing Agua IOT status sensor. The selected entities must belong to Agua IOT.
6. Verify that the diagnostic entities mirror the selected source values. Missing, unknown and unavailable sources remain unavailable; the integration never infers an alarm is cleared.

To remove: delete the integration entry, remove its own directory, and restart Home Assistant. Agua IOT remains unchanged. This is a diagnostic development preview, not a stable reset release. Initial installation and display of the existing alarm value were confirmed in Home Assistant on 2026-12-16. Live alarm transitions and unloading remain untested.

## Offline diagnostics and tests

Python 3.10+; offline analysis requires no additional dependencies.

```sh
python duke_diagnostics.py path/to/aguaiot-diagnostics.json
python -m unittest discover -s tests -v
```

The report identifies the known Duke register map. Do not commit raw diagnostics: they may contain private information.

## Development gates

- v0.1.0: offline diagnostic tool.
- v0.2.0: read-only entity observation, config flow, and regression tests.
- Operational reset: not implemented. The manufacturer's Easy Connect Plus manual, section 7.4, specifies alarm reset from the stove display only. A supported native remote procedure has not been identified.

## References

- https://github.com/vincentwolsink/home_assistant_micronova_agua_iot/pull/377
- https://github.com/vincentwolsink/home_assistant_micronova_agua_iot/pull/381
- https://grp.cadelsrl.com/documents/89020039.pdf (Easy Connect Plus manual)

No upstream source code is copied.
