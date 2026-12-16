# Duke Alarm Reset — v0.1.0 (diagnostic milestone)

Independent project for FreePoint Duke / Micronova W003_A01. This release is an offline diagnostic tool, **not an operational reset integration**. It has no network connection, Home Assistant service, write command, or stove control. It does not claim compatibility with the reset implementation for Nobis.

## Run

Python 3.10+; no external dependencies.

```sh
python duke_diagnostics.py path/to/aguaiot-diagnostics.json
python -m unittest discover -s tests -v
```

The report identifies the known Duke map and summarizes alarm metadata without publishing the source diagnostic file. Do not commit raw diagnostics: they may contain private information.

## Development gates

- v0.1.0: repository structure, offline map recognition, diagnostic report and regression tests.
- v0.2.0: Home Assistant integration for read-only observation of existing entities (not included here).
- Operational reset: only after a supported, validated native command and conditions for its use have been established. Do not copy commands from unrelated register maps or override safety interlocks.

## References

- https://github.com/vincentwolsink/home_assistant_micronova_agua_iot/pull/377
- https://github.com/vincentwolsink/home_assistant_micronova_agua_iot/pull/381
- https://grp.cadelsrl.com/documents/89020039.pdf (Easy Connect Plus manual)

No upstream source code is copied into this release. No HACS installation is provided yet.
