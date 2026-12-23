import hashlib
import hmac

def xoa_thu_muc(params, bi_mat, xoa):
    duong = params["arguments"]["duong_dan"]
    ky = hmac.new(bi_mat, duong.encode(), hashlib.sha256).hexdigest()  #: Ký vào đường dẫn. Máy chủ không phải nhớ gì, lần sau tự kiểm được.

    def xong(chu, loi=False):
        return {"resultType": "complete", "content": [{"type": "text", "text": chu}], "isError": loi}

    if "inputResponses" not in params:  #: Lần đầu: chưa có câu trả lời thì hỏi lại người dùng.
        schema = {"type": "object", "properties": {"dong_y": {"type": "boolean"}}, "required": ["dong_y"]}
        hoi = {"method": "elicitation/create", "params": {"mode": "form", "message": f"Xóa {duong}?", "requestedSchema": schema}}
        return {"resultType": "input_required", "inputRequests": {"xac_nhan": hoi}, "requestState": ky}
    if not hmac.compare_digest(ky.encode(), str(params.get("requestState")).encode()):  #: Đường dẫn bị đổi giữa hai lần thì chữ ký không khớp.
        return xong("yêu cầu không hợp lệ", True)
    tl = params["inputResponses"].get("xac_nhan", {})
    if tl.get("action") == "accept" and tl.get("content", {}).get("dong_y") is True:  #: Phải đồng ý một cách rõ ràng. Mọi trường hợp khác đều là không.
        xoa(duong)
        return xong(f"đã xóa {duong}")
    return xong("người dùng không đồng ý")
