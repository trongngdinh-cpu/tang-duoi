def doc(r):
    chu = "".join(b.get("text", "") for b in r.get("content", []) if b.get("type") == "text")
    ten = {"end_turn": "xong", "stop_sequence": "xong", "max_tokens": "bi cat", "tool_use": "goi ham", "refusal": "tu choi"}
    return chu, ten.get(r.get("stop_reason"), "khong ro")
