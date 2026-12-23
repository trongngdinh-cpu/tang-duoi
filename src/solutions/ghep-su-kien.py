def ghep(su_kien):
    chu, ly_do, vao, ra, xong = [], None, 0, 0, False
    for e in su_kien:
        match e:
            case {"type": "message_start", "message": {"usage": {"input_tokens": n}}}:
                vao = n
            case {"type": "content_block_delta", "delta": {"type": "text_delta", "text": t}}:
                chu.append(t)  #: Gom từng mẩu chữ, nối một lần ở cuối.
            case {"type": "message_delta", "delta": {"stop_reason": l}, "usage": {"output_tokens": n}}:
                ly_do, ra = l, n
            case {"type": "message_stop"}:
                xong = True
    return "".join(chu), ly_do if xong else "dut", vao, ra  #: Không thấy `message_stop` là đường truyền bị đứt, câu trả lời chưa đủ dù trông có vẻ xong.
