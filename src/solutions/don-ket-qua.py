def don(tin, giu, nguong):
    la = lambda b: isinstance(b, dict) and b.get("type") == "tool_result"
    con = sum(la(b) for t in tin if isinstance(t["content"], list) for b in t["content"])  #: Đếm trước có tất cả bao nhiêu kết quả công cụ.
    ra = []
    for t in tin:
        if isinstance(t["content"], list):
            khoi = []
            for b in t["content"]:
                if la(b):
                    con -= 1
                    if con >= giu and len(b["content"]) > nguong:  #: Giữ nguyên vài kết quả gần nhất, cái cũ mà dài thì lược bỏ.
                        b = b | {"content": f"[đã lược bỏ {len(b['content'])} ký tự]"}  #: Tạo dict mới bằng `|` để không sửa vào lịch sử gốc.
                khoi.append(b)
            t = t | {"content": khoi}
        ra.append(t)
    return ra
