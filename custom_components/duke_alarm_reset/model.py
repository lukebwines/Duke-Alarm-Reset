"""Pure functions for read-only observation; no control logic."""

def observed_value(value: str | None) -> str | None:
    """Mirror an available state verbatim; never infer absence of an alarm."""
    if value is None or value in ("unknown", "unavailable", ""):
        return None
    return value


def valid_source(platform: str, domain: str, unique_id: str, kind: str) -> bool:
    """Check the Agua IOT 2.9.2 sensor identity format."""
    suffixes = {"alarm": "_alarms_get", "status": "_status_get"}
    return (
        kind in suffixes
        and platform == "aguaiot"
        and domain == "sensor"
        and isinstance(unique_id, str)
        and unique_id.endswith(suffixes[kind])
        and len(unique_id) > len(suffixes[kind])
    )
