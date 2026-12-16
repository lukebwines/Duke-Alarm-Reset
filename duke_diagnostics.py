"""Offline, read-only inspection of Micronova Agua IOT diagnostics."""
import argparse
import json
from pathlib import Path

DUKE_MAP = "8DFF5A02-A743-4054-87D4-C29B1FB04DAD"


def inspect_diagnostics(document):
    """Return an allowlisted summary; never include private device identifiers."""
    data = document.get("data", {})
    entry = data.get("entry", {}).get("data", {})
    devices = data.get("devices", {})
    result = []
    for device in entry.get("ble_bootstrap_devices", []):
        info = device.get("device_info", {})
        map_id = str(device.get("id_registers_map") or info.get("id_registers_map", "")).upper()
        if map_id != DUKE_MAP:
            continue
        original = device.get("register_map", {})
        active = devices.get(device.get("name"), {})
        alarm_count = sum(isinstance(v, dict) and v.get("reg_key_group") == "alarms" for v in active.values())
        alarm_codes = sorted({str(v.get("description", "")).split()[0] for v in original.get("alarms_get", {}).get("enc_val", []) if v.get("lang") == "ITA" and v.get("description")})
        result.append({
            "model": "Duke 12 Airtight Titan" if str(info.get("cod_art")) == "7020045" else "Duke-family map",
            "article_code": "7020045" if str(info.get("cod_art")) == "7020045" else None,
            "map_recognized": True,
            "active_register_count": len(active) if isinstance(active, dict) else None,
            "alarm_register_count": alarm_count,
            "alarm_codes": alarm_codes,
            "reset_support": "not_validated",
            "operation": "read_only",
        })
    return {"schema_version": 1, "devices": result, "integration_version": document.get("integration_manifest", {}).get("version"), "reset_implemented": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("diagnostics", type=Path)
    args = parser.parse_args()
    try:
        result = inspect_diagnostics(json.loads(args.diagnostics.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        parser.exit(2, f"Unable to parse diagnostics ({type(exc).__name__}).\n")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
