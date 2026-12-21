"""0055: strict command envelope for offline broker experiments only."""
import re
import json

def parse_command(raw: bytes) -> tuple[str, str, str]:
    if not isinstance(raw, bytes) or len(raw) > 512:
        raise ValueError("Invalid envelope")
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate field")
            result[key] = value
        return result
    obj = json.loads(raw.decode("ascii"), object_pairs_hook=unique)
    if not isinstance(obj, dict) or set(obj) != {"operation", "hash", "request_id"}:
        raise ValueError("Invalid fields")
    op, target, request = (obj[k] for k in ("operation", "hash", "request_id"))
    if not all(isinstance(v, str) for v in (op, target, request)):
        raise ValueError("Invalid types")
    if op not in ("START", "STOP"):
        raise ValueError("Invalid operation")
    if not re.fullmatch(r"[a-fA-F0-9]{40}|[a-fA-F0-9]{64}", target):
        raise ValueError("Invalid hash")
    if not re.fullmatch(r"[a-f0-9]{32}", request):
        raise ValueError("Invalid request id")
    return op, target.lower(), request
