def don(tin, giu, nguong):
    la = lambda b: isinstance(b, dict) and b.get("type") == "tool_result"
    con = sum(la(b) for t in tin if isinstance(t["content"], list) for b in t["content"])
    ra = []
    for t in tin:
        if isinstance(t["content"], list):
            khoi = []
            for b in t["content"]:
                if la(b):
                    con -= 1
                    if con >= giu and len(b["content"]) > nguong:
                        b = b | {"content": f"[đã lược bỏ {len(b['content'])} ký tự]"}
                khoi.append(b)
            t = t | {"content": khoi}
        ra.append(t)
    return ra
