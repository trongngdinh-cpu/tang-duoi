def sua(goi, quy_tac, so_lan=1):
    def boc(*a, **k):
        for lan in range(so_lan + 1):
            try:
                return {"ok": True, "gia_tri": goi(*a, **k)}
            except Exception as e:
                chu = str(e).lower()
                q = next((q for q in quy_tac if isinstance(e, q[0]) and (q[1] is None or q[1].lower() in chu)), None)
                if q is None:
                    return {"ok": False, "loi": f"lỗi lạ: {type(e).__name__}", "thu_lai": False}
                if not q[3] or lan == so_lan:
                    return {"ok": False, "loi": q[2], "thu_lai": q[3]}
    return boc
