"""Pure functions for read-only observation; no control logic."""

def observed_value(value: str | None) -> str | None:
    """Mirror an available state verbatim; never infer absence of an alarm."""
    if value is None or value in ("unknown", "unavailable", ""):
        return None
    return value
