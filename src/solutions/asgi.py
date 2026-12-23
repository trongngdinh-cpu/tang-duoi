def bien(xu_ly, toi_da=1_000_000):
    async def app(scope, receive, send):
        if scope["type"] != "http":
            raise NotImplementedError(scope["type"])

        async def gui(ma, dau, than):
            hd = [(k.lower().encode("latin-1"), str(v).encode("latin-1")) for k, v in dau.items()]
            la_bytes = isinstance(than, bytes)
            if la_bytes and not any(k == b"content-length" for k, _ in hd):
                hd.append((b"content-length", str(len(than)).encode()))
            try:
                await send({"type": "http.response.start", "status": ma, "headers": hd})  #: Mã và header phải đi **trước** phần thân, và chỉ gửi một lần.
                if la_bytes:
                    await send({"type": "http.response.body", "body": than, "more_body": False})
                    return
                async for khuc in than:
                    if khuc:
                        await send({"type": "http.response.body", "body": khuc, "more_body": True})  #: Gửi từng khúc, người dùng thấy chữ chảy ra dần.
                await send({"type": "http.response.body", "body": b"", "more_body": False})
            except OSError:  #: Người dùng đóng trình duyệt giữa chừng là chuyện thường, không phải lỗi của ta.
                pass
            finally:
                if not la_bytes:
                    await than.aclose()

        body, con = b"", True
        while con:
            m = await receive()
            if m["type"] == "http.disconnect":
                return
            body += m.get("body", b"")
            con = m.get("more_body", False)
            if len(body) > toi_da:  #: Kiểm kích thước trong lúc nhận. Đợi nhận hết rồi mới kiểm thì bộ nhớ đã đầy.
                return await gui(413, {}, b"Payload Too Large")
        yc = {"method": scope["method"], "path": scope["path"], "body": body,
              "headers": {k.decode("latin-1").lower(): v.decode("latin-1") for k, v in scope["headers"]}}
        try:
            ma, dau, than = await xu_ly(yc)
        except Exception:
            ma, dau, than = 500, {}, b"Internal Server Error"
        await gui(ma, dau, than)

    return app
