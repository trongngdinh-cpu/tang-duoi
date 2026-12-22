import json


def mo(ten, mac_dinh):
    try:
        with open(ten, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        with open(ten, "w", encoding="utf-8") as f:
            json.dump(mac_dinh, f, ensure_ascii=False)
        return mac_dinh
    except json.JSONDecodeError:
        return mac_dinh
