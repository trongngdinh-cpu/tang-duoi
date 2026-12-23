def cat(tin, dem, C):
    dau_duoc = lambda t: t["role"] == "user" and (isinstance(t["content"], str) or not any(b.get("type") == "tool_result" for b in t["content"]))
    tong, tu = 0, len(tin)
    for i in range(len(tin) - 1, -1, -1):
        tong += dem(tin[i])
        if tong > C:
            break
        if dau_duoc(tin[i]):
            tu = i
    return tin[tu:]
