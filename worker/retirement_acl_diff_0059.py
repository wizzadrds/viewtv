from __future__ import annotations

BASELINE = {
    "Administrators": "FullControl",
    "SYSTEM": "FullControl",
    "Users": "ReadAndExecute",
    "AuthenticatedUsers": "Modify",
}

TARGET = {
    "Administrators": "FullControl",
    "SYSTEM": "FullControl",
    "Users": "ReadAndExecute",
}


def acl_diff_0059() -> dict[str, tuple[str | None, str | None]]:
    keys = sorted(set(BASELINE) | set(TARGET))
    out = {}
    for key in keys:
        before = BASELINE.get(key)
        after = TARGET.get(key)
        if before != after:
            out[key] = (before, after)
    return out


def validate_minimal_diff() -> None:
    diff = acl_diff_0059()
    if diff != {"AuthenticatedUsers": ("Modify", None)}:
        raise RuntimeError("0059 acl diff is not minimal")
