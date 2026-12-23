import json

def tach(du, manh):
    def doc(d):
        try:
            g = json.loads(d)
        except json.JSONDecodeError:
            return None
        return g if isinstance(g, dict) else None

    *dong, du = (du + manh).split("\n")
    return [doc(d) for d in dong if d.strip()], du
