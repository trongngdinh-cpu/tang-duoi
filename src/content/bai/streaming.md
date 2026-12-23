---
title: Streaming, chữ chảy ra từng chút
phase: 8
order: 5
summary: Tổng thời gian không đổi, nhưng người dùng thấy nhanh gấp mười. Giao thức SSE và những chỗ dễ gãy.
pattern: đọc từng mảnh, ghép lại, xử lý khi đứt giữa chừng
needs: [goi-llm, iterator-generator]
mainTask: doc-sse
lab:
  id: streaming
  title: Mảnh mạng không trùng với sự kiện
  text: Dữ liệu tới bị cắt ở chỗ bất kỳ. Bộ đệm ghép lại thành từng sự kiện trọn vẹn.
sources:
  - "Server-sent events, WHATWG | https://html.spec.whatwg.org/multipage/server-sent-events.html | Định dạng SSE chính thức"
  - "Claude Docs, Streaming | https://platform.claude.com/docs/en/build-with-claude/streaming | Các loại sự kiện khi stream"
---

# 1. Hai quán phở
> Quán A: chờ 10 phút, bưng ra cả tô. Quán B: 1 phút có trà, 2 phút có rau, rồi tô phở, cũng xong lúc 10 phút.

:::hoi doan-1 tay
Quán nào có cảm giác nhanh hơn?
- [ ] Như nhau, cùng 10 phút :: Đồng hồ nói vậy, người thì không.
- [x] Quán B :: Người dùng bỏ đi vì **im lặng**, không phải vì tổng thời gian. Chữ đầu tiên hiện sau nửa giây thì họ sẵn lòng đọc suốt 20 giây sau.
- [ ] Quán A vì không bị làm phiền :: Hiếm ai nghĩ vậy khi đang đói.
:::

:::hoi nhac-1 tay
Nhắc bài Iterator. Vì sao hàm stream nên là generator?
- [x] Nó đưa ra từng mảnh ngay khi có, không gom hết vào bộ nhớ :: Trả về list thì phải chờ tới mảnh cuối, mất hết ý nghĩa.
- [ ] Vì generator chạy nhanh hơn hàm thường nên chữ hiện ra sớm hơn :: Tổng thời gian gần như nhau.
- [ ] Vì API bắt buộc :: API chỉ gửi byte, bạn đọc thế nào tùy bạn.
:::

# 2. Băng chuyền sushi
> Đĩa ra tới đâu lấy tới đó.

Có điều băng chuyền này cắt ngang mọi thứ. Lúc thì nửa đĩa, lúc thì ba đĩa dính nhau. Bạn phải có một cái **khay**: đổ mọi thứ vào khay, thấy đủ một đĩa thì mới bưng lên bàn.

Mạng cũng vậy. Máy chủ gửi 5 sự kiện, bạn có thể nhận thành 2 mảnh, cắt ở giữa chữ "ế".

# 3. Giao thức SSE
> Chữ thuần qua HTTP, mỗi sự kiện cách nhau một dòng trống.

## Vì sao cần

Câu trả lời 600 token, tốc độ 60 token mỗi giây: mất 10 giây. Chờ trọn vẹn thì người dùng nhìn màn hình trống 10 giây và tưởng hỏng. Hiện chữ ngay khi có thì sau nửa giây họ đã đọc được. **Tổng thời gian không đổi**, chỉ cảm giác đổi.

## Vì sao cần bộ đệm

Mạng không gửi theo "sự kiện", nó gửi theo từng gói byte. Một sự kiện có thể bị cắt làm đôi, thậm chí cắt giữa một chữ:

:::chay cat_giua_chu.py
goc = "data: thế\n\n".encode()
manh = [goc[:9], goc[9:]]  #: Gói tin bị cắt đúng giữa chữ "ế", vốn chiếm 3 byte.
for m in manh:
    print(m, "→", m.decode(errors="replace"))  #: Giải mã từng mảnh thì chữ vỡ thành dấu �.
dem = b""
for m in manh:
    dem += m  #: Đổ vào khay trước.
    if dem.endswith(b"\n\n"):  #: Thấy dòng trống mới biết là đủ một sự kiện.
        print("đủ một sự kiện:", dem.decode().strip())  #: Lúc này giải mã mới an toàn.
:::

Đây là lỗi rất dễ lọt: thử trên máy mình thì gói tin luôn trọn vẹn, đưa lên mạng thật mới vỡ, mà chỉ vỡ với chữ có dấu.


```
event: content_block_delta
data: {"type": "content_block_delta", "delta": {"type": "text_delta", "text": "Xin"}}

event: content_block_delta
data: {"type": "content_block_delta", "delta": {"type": "text_delta", "text": " chào"}}

event: message_stop
data: {"type": "message_stop"}
```

Luật đọc:

- Dòng `data:` là nội dung, nhiều dòng `data:` thì nối bằng xuống dòng.
- Dòng trống là **hết một sự kiện**.
- Dòng bắt đầu bằng `:` là ghi chú, dùng để giữ kết nối sống. Bỏ qua.

**Hai con số phải đo**: thời gian tới chữ đầu tiên (*time to first token*) và số token mỗi giây sau đó. Prompt dài làm chậm số thứ nhất, câu trả lời dài không làm chậm số nào cả.

**Khi nào không nên stream?** Khi kết quả là cho máy đọc: JSON phải trọn vẹn mới dùng được. Khi phải kiểm duyệt trước khi hiện: chữ đã hiện ra thì không rút lại được.

:::hoi vi-sao tay
Stream đang chạy thì đứt mạng ở giữa câu. Nên làm gì?
- [ ] Gọi lại API để nối tiếp đúng từ chữ bị đứt, giống như tải tiếp một file :: Đa số API không cho nối lại đúng chỗ.
- [x] Giữ phần đã có, báo rõ là chưa xong, và cho người dùng thử lại :: Im lặng coi như xong là tệ nhất: người đọc tưởng câu trả lời chỉ có vậy. Chỉ khi thấy sự kiện kết thúc mới được coi là xong.
- [ ] Xóa hết, không nói gì :: Mất công người dùng vừa đọc.
:::

# 4. Khay ghép mảnh
> Dấu / là xuống dòng, hai dấu // là hết một sự kiện.

:::thuat khoa=doc-sse
## Bộ đệm
goi: ghep(manh)
nhap: manh = ["data: Xi", "n//data: ch", "ào//data: bạ", "n//"] :: Các mảnh mạng nhận được
mau: Ba sự kiện trong một mảnh | manh=["data: a//data: b//data: c//"]
mau: Đứt giữa chừng | manh=["data: xong một//data: dở da"]
mau: Cắt ngay giữa dấu ngăn | manh=["data: a/", "/data: b//"]
kiem: 1 <= len(manh) <= 6 and all(isinstance(m, str) and len(m) <= 40 for m in manh) :: 1 tới 6 mảnh, mỗi mảnh tới 40 ký tự.
ve: hang manh | sang=[i] if i is not None else [] | ten=Mảnh mạng
ve: tu {"khay": khay} | ten=Bộ đệm
ve: hang ra | sang=[len(ra) - 1] if ra else [] | ten=Sự kiện trọn vẹn đã đưa ra
---
#%%
def ghep(manh):
    khay, ra, i = "", [], None
    for i, m in enumerate(manh):  #= Nhận một mảnh
        khay += m  #= Đổ vào khay  #: Nhận "{m}", khay giờ là "{khay}".
        while "//" in khay:  #= Trong khay có đủ một sự kiện chưa  #: || Thấy dấu hết sự kiện, lấy ra được. || Chưa đủ, chờ mảnh sau.
            dau, khay = khay.split("//", 1)
            ra.append(dau.removeprefix("data: "))  #= Lấy ra, phần còn lại để trong khay  #: Đưa ra "{ra[-1]}". Khay còn "{khay}".
    i = None
    return ra  #: {"Khay sạch, mọi sự kiện đều trọn vẹn." if not khay else 'Hết dữ liệu mà khay còn "' + khay + '": kết nối đứt giữa chừng, phải báo.'}
:::

# 5. Tự code: đọc SSE
> Đầu vào là byte, cắt ở chỗ bất kỳ, kể cả giữa một chữ tiếng Việt.

:::code doc-sse
:::

# 6. Trong AI: đo cảm giác nhanh
> Cùng một câu trả lời, ba cách hiện.

:::chay do_toc_do_cam_nhan.py
def mo_phong(vao, ra, stream, doc_moi_giay=2500, viet_moi_giay=60):  #: `vao` là số token của prompt, `ra` là số token trả lời.
    dau = 0.25 + vao / doc_moi_giay  #: Chờ mạng, rồi đọc hết prompt, rồi mới có chữ đầu tiên.
    xong = dau + ra / viet_moi_giay  #: Sau đó viết từng token một.
    return (dau if stream else xong), xong  #: Không stream thì chỉ thấy chữ khi đã xong hết.
truong_hop = [
    ("câu hỏi ngắn", 200, 150),
    ("câu hỏi ngắn, trả lời dài", 200, 1200),
    ("dán tài liệu 40 nghìn token", 40000, 300),
]
print(f"{'':34}{'thấy chữ đầu':>14}{'xong':>8}")
for ten, vao, ra in truong_hop:
    for s in (False, True):
        a, b = mo_phong(vao, ra, s)
        print(f"{ten:28}{'stream' if s else 'chờ':>6}{a:13.1f}s{b:7.1f}s")  #: So cột "thấy chữ đầu" giữa hai dòng của cùng một trường hợp.
:::

Dòng cuối: stream không cứu được prompt quá dài. Muốn nhanh ở đó phải rút ngắn prompt hoặc dùng prompt caching.

# 7. Lỗi hay gặp
> Chạy tốt trên máy bạn, hỏng khi lên mạng thật.

:::hoi loi-1 tay
Trên máy thì chữ chảy đều. Đưa lên máy chủ có nginx phía trước thì chờ rồi hiện cả cục. Vì sao?
- [ ] Model chậm hơn trên máy chủ :: Tổng thời gian vẫn vậy.
- [x] Proxy gom dữ liệu lại rồi mới gửi đi :: Tắt bộ đệm của proxy cho đường này (`proxy_buffering off`), và gửi header `X-Accel-Buffering: no`.
- [ ] Trình duyệt không hỗ trợ :: Trình duyệt nào cũng hỗ trợ.
:::

:::hoi loi-2
Giải mã từng mảnh byte riêng lẻ. In ra gì?
```
b = "chế độ".encode()
try:
    print(b[:3].decode())
except UnicodeDecodeError:
    print("hỏng")
```
- [ ] ch :: 3 byte đầu gồm c, h và byte đầu của ế.
- [x] hỏng :: Cắt giữa ký tự. Ghép byte đủ một dòng rồi mới giải mã, hoặc dùng bộ giải mã tăng dần như ở bài BPE.
- [ ] chế :: Cần 5 byte mới đủ.
:::

# 8. Bài tập
> Bài cuối hiện JSON khi nó mới viết được một nửa.

:::baitap ghep-su-kien do-ttft json-do
:::

# 9. Kiểm tra
> Nhớ khay ghép đĩa sushi.

:::giaithich giai-thich
Vì sao phải có bộ đệm khi đọc stream? Làm sao biết câu trả lời đã thật sự xong?
- Mạng cắt dữ liệu ở chỗ bất kỳ nên một mảnh có thể chứa nửa sự kiện hoặc nhiều sự kiện.
- Đổ vào bộ đệm, thấy dấu hết sự kiện thì mới lấy ra xử lý.
- Cắt theo byte nên có thể đứt giữa một ký tự nhiều byte.
- Chỉ coi là xong khi nhận được sự kiện kết thúc, còn hết dữ liệu mà không có nó là bị đứt.
:::

:::hoi kt-1 tay
Stream làm giảm chi phí không?
- [x] Không, số token như nhau. Trừ khi người dùng bấm dừng sớm và bạn hủy request :: Nhớ đóng kết nối khi người dùng rời trang, không thì model vẫn viết tiếp và bạn vẫn trả tiền.
- [ ] Có, giảm một nửa, vì chữ gửi thành từng mảnh nhỏ thì nhà cung cấp tính rẻ hơn :: Không có giảm giá cho stream.
- [ ] Đắt hơn :: Cũng không.
:::
