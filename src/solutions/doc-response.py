def doc(r):
    chu = "".join(b.get("text", "") for b in r.get("content", []) if b.get("type") == "text")  #: Câu trả lời là một **danh sách khối**, không phải một chuỗi. Có thể có nhiều khối chữ, xen giữa là khối gọi hàm.
    ten = {"end_turn": "xong", "stop_sequence": "xong", "max_tokens": "bi cat", "tool_use": "goi ham", "refusal": "tu choi"}
    return chu, ten.get(r.get("stop_reason"), "khong ro")  #: Luôn nhìn `stop_reason`: `max_tokens` nghĩa là câu bị cắt giữa chừng, dùng tiếp là sai.
