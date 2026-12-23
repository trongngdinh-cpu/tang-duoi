PHIEN_BAN, KHA_NANG = "io.modelcontextprotocol/protocolVersion", "io.modelcontextprotocol/clientCapabilities"

def xu_ly(goi, cong_cu, ham):
    if "id" not in goi:  #: Không có `id` là gói thông báo, theo chuẩn thì không trả lời.
        return None

    def loi(ma, chu):  #: Hai hàm nhỏ để đóng gói câu trả lời, vì mọi nhánh đều cần.
        return {"jsonrpc": "2.0", "id": goi["id"], "error": {"code": ma, "message": chu}}

    def duoc(**kq):
        return {"jsonrpc": "2.0", "id": goi["id"], "result": {"resultType": "complete"} | kq}

    if goi.get("jsonrpc") != "2.0" or not isinstance(goi.get("method"), str):  #: Gói tin sai dạng.
        return loi(-32600, "gói tin không đúng JSON-RPC 2.0")
    p = goi.get("params") or {}
    meta = p.get("_meta") or {}
    if PHIEN_BAN not in meta or KHA_NANG not in meta:  #: Thiếu phiên bản hoặc khả năng.
        return loi(-32602, "thiếu _meta")
    if meta[PHIEN_BAN] != "2026-07-28":
        return loi(-32022, f"không hỗ trợ phiên bản {meta[PHIEN_BAN]}")
    if goi["method"] == "tools/list":  #: Xếp theo tên để lần nào cũng trả về cùng thứ tự, nhờ vậy cache dùng được.
        return duoc(tools=sorted(cong_cu, key=lambda c: c["name"]), ttlMs=300000, cacheScope="public")
    if goi["method"] != "tools/call":
        return loi(-32601, f"không có phương thức {goi['method']}")
    c = next((c for c in cong_cu if c["name"] == p.get("name")), None)  #: Tìm công cụ theo tên. Không có là lỗi **giao thức**.
    if c is None:
        return loi(-32602, f"không có công cụ {p.get('name')}")
    doi_so = p.get("arguments") or {}
    thieu = [k for k in c["inputSchema"].get("required", []) if k not in doi_so]  #: Thiếu tham số là lỗi **khi chạy công cụ**: trả về bình thường với `isError`, để model đọc và tự sửa.
    if thieu:
        chu, hong = f"thiếu đối số: {', '.join(thieu)}", True
    else:
        try:
            chu, hong = str(ham[c["name"]](**doi_so)), False  #: Chạy hàm thật.
        except Exception as e:
            chu, hong = str(e), True
    return duoc(content=[{"type": "text", "text": chu}], isError=hong)
