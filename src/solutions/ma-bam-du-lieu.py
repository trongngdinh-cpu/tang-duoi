import hashlib
import json

def van_tay(dong):
    chu = sorted(json.dumps(d, sort_keys=True, ensure_ascii=False) for d in dong)
    return hashlib.sha256("".join(c + "\n" for c in chu).encode()).hexdigest()[:12]
