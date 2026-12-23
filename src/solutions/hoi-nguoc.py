import hashlib
import hmac

def xoa_thu_muc(params, bi_mat, xoa):
    duong = params["arguments"]["duong_dan"]
    ky = hmac.new(bi_mat, duong.encode(), hashlib.sha256).hexdigest()

    def xong(chu, loi=False):
        return {"resultType": "complete", "content": [{"type": "text", "text": chu}], "isError": loi}

    if "inputResponses" not in params:
        schema = {"type": "object", "properties": {"dong_y": {"type": "boolean"}}, "required": ["dong_y"]}
        hoi = {"method": "elicitation/create", "params": {"mode": "form", "message": f"Xóa {duong}?", "requestedSchema": schema}}
        return {"resultType": "input_required", "inputRequests": {"xac_nhan": hoi}, "requestState": ky}
    if not hmac.compare_digest(ky.encode(), str(params.get("requestState")).encode()):
        return xong("yêu cầu không hợp lệ", True)
    tl = params["inputResponses"].get("xac_nhan", {})
    if tl.get("action") == "accept" and tl.get("content", {}).get("dong_y") is True:
        xoa(duong)
        return xong(f"đã xóa {duong}")
    return xong("người dùng không đồng ý")
