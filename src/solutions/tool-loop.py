def chay_mot(b, ham):
    ra = {"type": "tool_result", "tool_use_id": b["id"]}  #: Phần chung của mọi kết quả, luôn kèm đúng id.
    if b["name"] not in ham:  #: Model có thể bịa tên hàm. Nói cho nó biết có những hàm nào.
        return ra | {"content": f"không có hàm {b['name']}, chỉ có: {', '.join(ham)}", "is_error": True}
    try:
        return ra | {"content": str(ham[b["name"]](**b["input"]))}  #: Chạy hàm thật.
    except Exception as e:  #: Hàm hỏng thì gửi lỗi về làm kết quả, không để chương trình sập.
        return ra | {"content": f"{type(e).__name__}: {e}", "is_error": True}

def chay(model, hoi, ham, toi_da=5):
    tin = [{"role": "user", "content": hoi}]
    for lan in range(1, toi_da + 1):
        r = model(tin)
        if r["stop_reason"] != "tool_use":  #: Không gọi hàm nữa nghĩa là đã trả lời xong.
            return "".join(b["text"] for b in r["content"] if b["type"] == "text"), lan
        kq = [chay_mot(b, ham) for b in r["content"] if b["type"] == "tool_use"]  #: Một lượt có thể gọi **nhiều** hàm. Chạy hết, gom vào một tin nhắn.
        tin = [*tin, {"role": "assistant", "content": r["content"]}, {"role": "user", "content": kq}]  #: Ghi lại cả yêu cầu của model lẫn kết quả, để lượt sau nó thấy đủ.
    raise RuntimeError(f"sau {toi_da} lần gọi model vẫn chưa xong")  #: Có giới hạn số vòng, vì model có thể gọi hàm mãi không dừng.
