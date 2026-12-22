import json


def doc(ten, can):
    tot, hong = [], []
    with open(ten, encoding="utf-8") as f:
        for so, dong in enumerate(f, start=1):
            if not dong.strip():
                continue
            try:
                m = json.loads(dong)
            except json.JSONDecodeError:
                hong.append(so)
                continue
            if isinstance(m, dict) and all(k in m for k in can):
                tot.append(m)
            else:
                hong.append(so)
    return tot, hong
