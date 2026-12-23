import json

def tim(chu):
    d = json.JSONDecoder()
    for i, c in enumerate(chu):
        if c in "{[":
            try:
                return d.raw_decode(chu, i)[0]
            except json.JSONDecodeError:
                pass
    return None
