---
title: Mạng, TCP và HTTP
phase: 2
order: 7
summary: Từ lúc bấm Enter tới lúc trang hiện ra. Gói tin bị mất, tới sai thứ tự mà bạn vẫn nhận đủ là nhờ đâu.
pattern: chia tầng, đánh số và xác nhận
needs: [http-api, tien-trinh]
mainTask: rap-goi-tin
lab:
  id: mang-tcp
  title: TCP gửi lại gói bị mất
  text: Chọn gói nào bị mất, xem hai bên phát hiện và gửi lại.
videos:
  - "AEaKrq3SpW8 | The Internet: Crash Course Computer Science #29 | CrashCourse | Cả video | Nhìn toàn cảnh gói tin, TCP, UDP và DNS trước khi vào HTTP. | Khi nào người ta chọn UDP thay cho TCP?"
sources:
  - "MDN, Populating the page | https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/How_browsers_work | Các bước DNS, TCP, TLS rồi HTTP khi mở một trang"
  - "RFC 9293, Transmission Control Protocol | https://www.rfc-editor.org/rfc/rfc9293 | Số thứ tự, xác nhận và gửi lại"
  - "MDN, HTTP caching | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching | Cache-Control và ETag"
---

# 1. Bạn gõ một địa chỉ rồi bấm Enter
> Trang hiện ra sau nửa giây. Trong nửa giây đó có gì?

:::hoi doan-1 tay
Việc đầu tiên trình duyệt phải làm với `example.com` là gì?
- [ ] Gửi yêu cầu HTTP tới `example.com`, rồi chờ server trả lời :: Chưa biết gửi tới đâu.
- [x] Hỏi xem tên đó ứng với địa chỉ IP nào :: Mạng chỉ biết số, không biết tên. Danh bạ đổi tên thành số gọi là **DNS**.
- [ ] Tải file ảnh :: Còn lâu mới tới lượt.
:::

:::hoi nhac-1 tay
Nhắc bài HTTP và API. Server trả về mã 503 nghĩa là gì, và nên làm gì?
- [ ] Địa chỉ sai hoặc trang đã bị xóa, phải sửa lại rồi mới gửi :: Đó là 404.
- [x] Server đang quá tải, chờ một chút rồi thử lại :: Mã 5xx là lỗi phía server. Chờ lâu dần sau mỗi lần thử.
- [ ] Thành công :: Đó là 2xx.
:::

# 2. Gửi một cuốn sách bằng bưu thiếp
> Mỗi bưu thiếp chỉ viết được vài câu, có cái thất lạc, có cái tới trước cái tới sau.

Bạn sẽ làm gì? **Đánh số** từng tấm. Người nhận báo lại "đã nhận tới tấm số 7". Lâu không thấy báo thì gửi lại.

Internet đúng là như vậy. Dữ liệu bị cắt thành các **gói tin** khoảng 1 500 byte. Các gói đi theo những đường khác nhau, có thể mất, trùng, hoặc tới lộn xộn.

Người ta chia việc thành từng tầng, mỗi tầng lo một chuyện:

| Tầng | Lo chuyện gì |
|---|---|
| IP | Đưa một gói tới đúng máy. Không hứa sẽ tới nơi |
| TCP | Đánh số, xác nhận, gửi lại, xếp đúng thứ tự |
| TLS | Mã hóa để không ai đọc trộm. Chữ s trong https |
| HTTP | Hai bên nói gì: `GET /tin`, `200 OK` |

HTTP không cần biết gói nào bị mất. TCP không cần biết trong gói có gì. Mỗi tầng chỉ tin vào lời hứa của tầng ngay dưới. Đó là ý **trừu tượng hóa** mạnh nhất trong ngành máy tính.

# 3. Cái giá của mỗi lần kết nối
> Trước khi gửi được byte đầu tiên, hai bên phải chào hỏi mấy lượt.

Một lượt đi và về gọi là **RTT**. Từ Việt Nam sang Mỹ khoảng 200 ms, giới hạn bởi tốc độ ánh sáng, không mua được nhanh hơn.

- DNS: khoảng 1 lượt
- TCP bắt tay: 1 lượt
- TLS: 1 tới 2 lượt
- HTTP gửi và nhận: 1 lượt

Cộng lại gần một giây trước khi thấy chữ đầu tiên. Vì vậy phải **dùng lại kết nối**: các lần gọi sau chỉ tốn 1 lượt. `requests.Session` và `httpx.Client` làm việc đó.

:::hoi vi-sao tay
Gọi API 100 lần, mỗi lần `requests.get(...)` riêng. Đổi sang dùng chung một `Session` thì được gì?
- [ ] Gửi ít byte hơn hẳn, vì `Session` nén các yêu cầu lại với nhau :: Nội dung gửi đi vẫn vậy.
- [x] Bỏ được khoảng 99 lần bắt tay TCP và TLS :: Với server ở xa, đó là phần tốn thời gian nhất.
- [ ] Không được gì :: Đo thử sẽ thấy nhanh hơn vài lần.
:::

## Từ lúc gõ địa chỉ tới lúc thấy trang

1. **DNS**: đổi tên `vnexpress.net` thành địa chỉ IP, giống tra danh bạ.
2. **TCP bắt tay**: máy bạn gửi "SYN", bên kia đáp "SYN-ACK", bạn đáp "ACK". Giờ cả hai biết bên kia nghe được mình.
3. **TLS**: thống nhất khóa mã hóa, và kiểm tra đúng là trang đó chứ không phải kẻ giả mạo.
4. **HTTP**: gửi request, nhận response.

**Địa chỉ IP** chỉ tới một máy. **Cổng** (*port*) chỉ tới một chương trình trên máy đó: 80 cho http, 443 cho https, 5432 cho PostgreSQL. `localhost` hay `127.0.0.1` luôn là "chính máy này".

**TCP hay UDP?** TCP hứa giao đủ và đúng thứ tự, mất gói thì gửi lại. UDP không hứa gì, bắn đi rồi thôi. Gọi video dùng UDP: một khung hình mất rồi thì thà bỏ, chờ gửi lại chỉ làm hình giật.

:::chay may_chu_nho.py
yeu_cau = b"GET /chao?ten=Trong HTTP/1.1\r\nHost: localhost\r\n\r\n"  #: Đúng những byte mà trình duyệt gửi. Xuống dòng trong HTTP là `\r\n`, và dòng trống báo hết header.
def xu_ly(du_lieu):
    dong_dau = du_lieu.split(b"\r\n")[0].decode()  #: Dòng đầu tiên chứa mọi thứ quan trọng.
    method, duong, _ = dong_dau.split(" ")  #: Ba phần cách nhau bằng dấu cách: làm gì, với thứ gì, phiên bản nào.
    if method != "GET":
        return b"HTTP/1.1 405 Method Not Allowed\r\n\r\n"
    than = f"Chào {duong.split('=')[-1]}".encode()  #: Tạo nội dung trả về, đổi ra byte.
    dau = f"HTTP/1.1 200 OK\r\nContent-Length: {len(than)}\r\n\r\n"  #: `Content-Length` cho biết thân dài bao nhiêu byte. TCP là một dòng byte liên tục, không có số này thì bên nhận không biết lúc nào hết.
    return dau.encode() + than
print(xu_ly(yeu_cau).decode())
:::

Một máy chủ web thật cũng làm đúng việc này: nhận byte, đọc ra ý, gửi byte trả lời.

# 4. Gói bị mất thì sao
> Nhập số thứ tự các gói bị mất ở lần gửi đầu.

:::thuat
## TCP đơn giản
goi: gui(goi, mat, cua_so)
nhap: goi = ["Xin", "chào", "bạn", "mình", "là", "An"] :: Nội dung từng gói
nhap: mat = [2] :: Gói bị mất ở lần gửi đầu
nhap: cua_so = 3 :: Gửi tối đa bao nhiêu gói khi chưa được xác nhận
mau: Không mất gói nào | mat=[]
mau: Mất gói đầu | mat=[0]
mau: Gửi từng gói một | cua_so=1
kiem: 1 <= len(goi) <= 8 and 1 <= cua_so <= 8 :: Tối đa 8 gói.
ve: day goi | tro=dau | vung=dau,min(dau+cua_so,len(goi))-1 | xong=range(dau) | ten=Bên gửi. Viền đôi là đã được xác nhận
ve: day [goi[i] if i in nhan else "·" for i in range(len(goi))] | ten=Bên nhận đang có
ve: thu [{"role": a, "content": b} for a, b in nk[-5:]] | ten=Các gói gần nhất
bien: vong
---
def gui(goi, mat, cua_so):
    dau, nhan, mat, nk, vong = 0, set(), set(mat), [], 0  #: Bên gửi có {len(goi)} gói, mỗi gói đánh một số.
    while dau < len(goi):
        vong += 1
        for i in range(dau, min(dau + cua_so, len(goi))):
            if i in nhan:
                continue
            if i in mat:  #+ gói gửi đi  #: Gửi gói {i}: "{goi[i]}". || Gói này rơi mất giữa đường. || Tới nơi.
                mat.remove(i)
                nk.append(("gửi", f"gói {i} (mất)"))
            else:
                nhan.add(i)
                nk.append(("gửi", f"gói {i}: {goi[i]}"))
        cu = dau
        while dau in nhan:
            dau += 1
        nk.append(("nhận", f"tôi đã có đủ tới trước gói {dau}"))  #: Bên nhận báo: đã có đủ tới trước gói {dau}. {f"Thiếu gói {dau} nên các gói sau nó phải để tạm trong bộ đệm. Bên gửi chờ một lúc rồi gửi lại gói {dau}." if dau < len(goi) and dau < cu + cua_so and (dau + 1 in nhan or dau == cu) else "Cửa sổ trượt tới."}
    return " ".join(goi)  #: Ghép theo số thứ tự: "{" ".join(goi)}". Mất {vong} lượt đi về.
:::

So ba cách: cửa sổ bằng 1 thì mỗi gói tốn một lượt đi về. Cửa sổ lớn thì nhiều gói đi trong một lượt. TCP bắt đầu với cửa sổ nhỏ rồi tăng dần tới khi thấy mất gói.

# 5. Tự code: ráp gói tin
> Gói tới lộn xộn, có gói trùng, có gói tới sớm.

:::code rap-goi-tin
:::

# 6. Trong AI: streaming từng token
> LLM chưa viết xong mà chữ đã hiện ra.

:::chay sse.py
# Server gửi kiểu Server-Sent Events. Mạng cắt gói ở bất kỳ đâu, kể cả giữa một dòng.
goi_tin = [b'data: {"t": "Xin"}\n\nda', b'ta: {"t": " ch\xc3', b'\xa0o"}\n\n', b'data: [DONE]\n\n']  #: Ba gói byte như lúc đọc từ mạng. Ranh giới gói không trùng với ranh giới tin nhắn. `\xc3` và `\xa0` là hai nửa của chữ `à`.

import json
dem = b""  #: **Bộ đệm**: chỗ gom byte chưa dùng được.
for g in goi_tin:  #: Mỗi lượt nhận thêm một gói.
    dem += g  #: Nối vào đuôi.
    while b"\n\n" in dem:  #: Hai dấu xuống dòng báo hết một sự kiện. Dùng `while` vì một gói có thể chứa nhiều sự kiện.
        dong, dem = dem.split(b"\n\n", 1)  #: Cắt ở dấu đầu tiên: phần trước để xử lý, phần sau để lại trong bộ đệm.
        noi_dung = dong.decode().removeprefix("data: ")  #: Giờ mới `decode`. Làm sớm hơn, khi mới có nửa chữ `à`, sẽ báo `UnicodeDecodeError`.
        if noi_dung == "[DONE]":  #: Dấu hiệu hết của OpenAI và nhiều hãng khác.
            print("\n(hết)")
        else:
            print(json.loads(noi_dung)["t"], end="|")  #: Mở JSON, lấy chữ, in ra ngay.
:::

TCP chỉ hứa giao đủ byte theo đúng thứ tự, **không** hứa mỗi lần đọc là trọn một tin nhắn. Chữ "à" ở trên bị cắt đôi giữa hai gói. Phải gom vào bộ đệm tới khi đủ một sự kiện rồi mới giải mã. Phase 8 dùng lại đoạn này.

# 7. Lỗi hay gặp
> Mạng hỏng là chuyện bình thường, không phải ngoại lệ.

:::hoi loi-1 tay
Gọi API không đặt `timeout`. Server nhận yêu cầu rồi im lặng mãi. Chương trình của bạn ra sao?
- [ ] Tự báo lỗi sau 30 giây :: `requests` mặc định không có giới hạn nào.
- [x] Đứng chờ vô hạn :: Vài chục yêu cầu như vậy là cả server của bạn treo. **Luôn** đặt timeout cho mọi lời gọi mạng.
- [ ] Nhận kết quả rỗng :: Nó không nhận được gì cả.
:::

:::hoi loi-2 tay
Đổi địa chỉ IP của server, cập nhật DNS xong, nhưng nhiều người vẫn vào server cũ. Vì sao?
- [ ] DNS bị hỏng :: Nó đang làm đúng việc.
- [x] Kết quả DNS được cất lại trong một thời gian :: Mỗi bản ghi có hạn dùng gọi là TTL. Trước khi chuyển server, giảm TTL xuống vài phút, và giữ server cũ chạy tới khi hết hạn.
- [ ] Trình duyệt của họ quá cũ nên không hiểu địa chỉ IP mới :: Không liên quan.
:::

# 8. Bài tập
> Viết những mảnh nhỏ của một trình duyệt.

:::baitap tach-url doc-http cache-http
:::

# 9. Kiểm tra
> Kể lại hành trình từ Enter tới trang web.

:::giaithich giai-thich
Kể các bước từ lúc gõ `https://example.com` tới lúc nhận được trang, và nêu một chỗ có thể tiết kiệm thời gian.
- DNS đổi tên miền thành địa chỉ IP.
- TCP bắt tay để hai bên thống nhất số thứ tự, rồi TLS thỏa thuận khóa mã hóa.
- Trình duyệt gửi yêu cầu HTTP, server trả về nội dung, chia thành nhiều gói tin.
- Tiết kiệm được bằng cách dùng lại kết nối, cất lại kết quả DNS, hoặc cache nội dung.
:::

:::hoi kt-1 tay
IP không hứa gói tin tới nơi. Vậy vì sao tải file 1 GB vẫn đúng từng byte?
- [ ] Vì mạng ngày nay không mất gói :: Vẫn mất, nhất là Wi-Fi.
- [x] Vì TCP đánh số, xác nhận và gửi lại những gói bị thiếu :: Mỗi tầng bù đắp cho điểm yếu của tầng dưới.
- [ ] Vì HTTP tính lại tổng của cả file, sai thì tự tải lại từ đầu :: HTTP giao hẳn việc đó cho TCP.
:::
