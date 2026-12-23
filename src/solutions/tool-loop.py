def chay_mot(b, ham):
    ra = {"type": "tool_result", "tool_use_id": b["id"]}
    if b["name"] not in ham:
        return ra | {"content": f"không có hàm {b['name']}, chỉ có: {', '.join(ham)}", "is_error": True}
    try:
        return ra | {"content": str(ham[b["name"]](**b["input"]))}
    except Exception as e:
        return ra | {"content": f"{type(e).__name__}: {e}", "is_error": True}

def chay(model, hoi, ham, toi_da=5):
    tin = [{"role": "user", "content": hoi}]
    for lan in range(1, toi_da + 1):
        r = model(tin)
        if r["stop_reason"] != "tool_use":
            return "".join(b["text"] for b in r["content"] if b["type"] == "text"), lan
        kq = [chay_mot(b, ham) for b in r["content"] if b["type"] == "tool_use"]
        tin = [*tin, {"role": "assistant", "content": r["content"]}, {"role": "user", "content": kq}]
    raise RuntimeError(f"sau {toi_da} lần gọi model vẫn chưa xong")
