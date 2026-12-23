---
title: Test tích hợp với LLM
phase: 11
order: 2
summary: Test không được gọi API thật mỗi lần chạy. Ghi lại rồi phát lại, dựng máy chủ giả, và giữ vài test thật chạy mỗi đêm.
pattern: nhiều test nhỏ và nhanh, ít test to và thật
needs: [test-tinh-chat, goi-llm]
mainTask: ghi-phat-lai
lab:
  id: test-tich-hop
  title: Băng ghi âm
  text: Lần đầu gọi thật và ghi lại. Từ lần hai phát lại từ băng.
sources:
  - "The Practical Test Pyramid | https://martinfowler.com/articles/practical-test-pyramid.html | Bao nhiêu test ở mỗi tầng"
  - "VCR.py | https://vcrpy.readthedocs.io/en/latest/ | Ghi và phát lại HTTP cho test"
---

# 1. Diễn tập chữa cháy
> Mỗi lần diễn tập có đốt cả tòa nhà không?

:::hoi doan-1 tay
Bộ test có 200 ca, ca nào cũng gọi API LLM thật. Chuyện gì xảy ra sau một tháng?
- [ ] Rất đáng tin, vì mọi thứ đều chạy thật y như lúc người dùng dùng :: Đáng tin, nếu có ai chịu chạy nó.
- [x] Chậm 15 phút, tốn tiền, thỉnh thoảng đỏ vô cớ, rồi mọi người bỏ không chạy nữa :: Test không ai chạy thì bằng không có test.
- [ ] Không vấn đề gì :: Hỏi người trả hóa đơn.
:::

:::hoi nhac-1 tay
Nhắc bài SOLID. Làm sao để test một hàm có gọi API mà không gọi API?
- [x] Đưa hàm gọi vào **từ ngoài**, test thì đưa hàm giả :: Hầu hết bài tập trên web này làm vậy: `model`, `tim`, `nhung` đều là tham số.
- [ ] Ngắt mạng của máy rồi chạy test, hàm sẽ tự đổi sang dữ liệu có sẵn :: Nó sẽ báo lỗi chứ không chạy.
- [ ] Không test được :: Được, nếu thiết kế để test được.
:::

# 2. Kim tự tháp
> Đáy rộng: hàng trăm test nhỏ, vài mili giây. Đỉnh nhọn: vài test đi xuyên cả hệ thống.

- **Đơn vị**: một hàm, mọi thứ bên ngoài là giả. Chạy mỗi lần lưu file.
- **Tích hợp**: hai ba phần thật nối với nhau. Database thật trong container, LLM là băng ghi.
- **Đầu cuối**: như người dùng thật, gọi LLM thật. Vài chục ca, chạy mỗi đêm hoặc trước khi phát hành.

Ngược lại, kim tự tháp lộn đầu (toàn test đầu cuối) thì chậm, hay đỏ vô cớ, và khi đỏ không biết hỏng ở đâu.

# 3. Bốn công cụ
> Mỗi cái trả lời một câu hỏi khác nhau.

## Vì sao test hệ thống LLM khó hơn

| Hàm bình thường | Hàm gọi LLM |
|---|---|
| Cùng đầu vào, cùng đầu ra | Mỗi lần một khác |
| Vài micro giây | Vài giây |
| Miễn phí | Mỗi lần chạy tốn tiền |
| Luôn chạy được | Có lúc 429, có lúc đứt mạng |

Test chậm và lúc đỏ lúc xanh thì sau một tuần không ai chạy nữa. Vì vậy phải tách: **phần code của bạn** thì test nhanh, không cần mạng. **Phần model** thì đo bằng bộ đánh giá, ít khi chạy.

Mẹo để tách được: đừng gọi API ở giữa hàm. Hãy **nhận hàm gọi API như một tham số**.

```python
def tom_tat(van_ban, goi):          # goi là hàm gửi request
    r = goi({"messages": [...]})
    ...
```

Lúc chạy thật thì đưa hàm thật vào. Lúc test thì đưa một hàm giả, trả về đúng thứ bạn muốn thử: câu trả lời đẹp, JSON hỏng, lỗi 429.


**1. Hàm giả.** Trả về đúng thứ bạn soạn sẵn. "Code của tôi xử lý đúng khi model trả lời thế này không?" Dùng cho mọi nhánh lỗi: 429, JSON hỏng, bị cắt.

**2. Ghi và phát lại.** Lần đầu gọi thật, lưu vào file. Từ đó đọc file. "Code của tôi chạy đúng với câu trả lời thật không?" Khóa là nội dung request: đổi prompt thì phải ghi lại, và đó là điều **tốt**: bạn thấy ngay prompt đã đổi.

**3. Test hợp đồng.** Kiểm **hình dạng** của câu trả lời, không kiểm nội dung: có trường `usage` không, `arguments` là chuỗi hay dict. Chạy với API thật mỗi đêm. "Nhà cung cấp có đổi gì không?"

**4. Chấm điểm.** "Model trả lời có **tốt** không?" Đây không phải test xanh đỏ mà là đo lường, các bài sau lo.

**Đừng so chữ.** `assert tra_loi == "Thủ đô là Hà Nội."` sẽ đỏ ngay khi model viết khác đi một chữ. Kiểm điều kiện: có chữ "Hà Nội", dưới 50 từ, đúng schema.

:::hoi vi-sao tay
File băng ghi nên được commit vào git không?
- [ ] Không, đó là file do máy sinh ra, ai cần thì tự ghi lại :: Không có nó thì CI phải gọi thật.
- [x] Có, sau khi đã xóa khóa API và dữ liệu cá nhân :: Review pull request thấy được cả câu trả lời đã đổi ra sao. Nhưng quên lọc header `Authorization` là lộ khóa.
- [ ] Chỉ khi file nhỏ :: Cỡ không phải lý do chính.
:::

# 4. Ghi và phát
> Thử đổi prompt để thấy băng bị trượt.

:::thuat khoa=ghi-phat-lai
## Băng ghi
goi: chay(goi_lan, che_do)
nhap: goi_lan = ["thủ đô Pháp?", "2+2?", "thủ đô Pháp?"] :: Các prompt mà test gọi
nhap: che_do = "ghi" :: "ghi" hoặc "chỉ phát"
mau: Trên CI, băng đã có đủ | che_do="chỉ phát" | goi_lan=["thủ đô Pháp?", "thủ đô Pháp?"]
mau: Trên CI, ai đó vừa sửa prompt | che_do="chỉ phát" | goi_lan=["Thủ đô nước Pháp?"]
kiem: che_do in ("ghi", "chỉ phát") and 1 <= len(goi_lan) <= 6 :: Tới 6 lần gọi, chế độ ghi hoặc chỉ phát.
ve: tu bang_ghi | sang=[k] if k in bang_ghi else [] | ten=Băng trên đĩa
ve: bang nk | cot=["prompt", "lấy từ đâu"] | o=(len(nk) - 1, 1) if nk else None | ten=Các lần gọi
ve: tu {"lần gọi API thật": that} | ten=Tiền
---
API = {"thủ đô Pháp?": "Paris", "2+2?": "4"}
#%%
def chay(goi_lan, che_do):
    bang_ghi = {"thủ đô Pháp?": "Paris"} if che_do == "chỉ phát" else {}
    nk, that, k = [], 0, None
    for k in goi_lan:  #= Test gọi model
        if k in bang_ghi:  #= Có trong băng chưa  #: Khóa là nội dung request. || Có: phát lại, mất vài micro giây. || Chưa có.
            nk.append([k, "băng"])
            continue
        if che_do == "chỉ phát":
            nk.append([k, "LỖI"])
            return nk  #= Trên CI thì không được gọi thật  #: Test đỏ với lời nhắn: "chưa ghi băng cho prompt này, chạy lại với chế độ ghi". Không âm thầm gọi API.
        that += 1
        bang_ghi[k] = API.get(k, "...")
        nk.append([k, "API thật"])  #= Gọi thật rồi ghi vào băng  #: Tốn tiền một lần duy nhất.
    k = None
    return nk  #: {that} lần gọi thật trên {len(goi_lan)} lần. Lần chạy test sau: 0.
:::

# 5. Tự code: máy ghi âm cho LLM
> Lọc bí mật, phát theo thứ tự, và nói rõ khi thiếu băng.

:::code ghi-phat-lai
:::

# 6. Trong AI: một test đầu cuối không cần mạng
> Máy chủ giả nói đúng giao thức, kể cả lúc hỏng.

:::chay may_chu_gia.py
import json
class MayChuGia:  #: Nhận một kịch bản: danh sách các câu trả lời, lấy ra lần lượt.
    def __init__(self, *kich_ban):
        self.kich_ban = list(kich_ban)
        self.nhan = []  #: Ghi lại mọi request đã nhận, để lát nữa kiểm.
    def __call__(self, req):
        self.nhan.append(json.loads(json.dumps(req)))  #: Chép lại qua JSON, để sau này có sửa bản gốc cũng không ảnh hưởng.
        return self.kich_ban.pop(0)
def noi(chu):  #: Câu trả lời bình thường.
    return 200, {"content": [{"type": "text", "text": chu}], "stop_reason": "end_turn"}
def goi_ham(ten, d):  #: Câu trả lời đòi chạy hàm.
    return 200, {"content": [{"type": "tool_use", "id": "t1", "name": ten, "input": d}], "stop_reason": "tool_use"}
def tro_ly(gui, hoi, cho=lambda s: None):  #: Đây là **code cần test**. `gui` và `cho` được đưa từ ngoài vào.
    tin, thu = [{"role": "user", "content": hoi}], 0
    while True:
        ma, r = gui({"messages": tin})
        if ma == 429 and thu < 3:  #: Quá tải: chờ gấp đôi rồi gọi lại, tối đa 3 lần.
            thu += 1
            cho(2 ** thu)
            continue
        if ma != 200:
            return f"lỗi {ma}"
        if r["stop_reason"] != "tool_use":  #: Không đòi chạy hàm nữa thì đó là câu trả lời cuối.
            return r["content"][0]["text"]
        g = r["content"][0]  #: Chạy hàm, gửi kết quả lại kèm đúng `id`.
        kq = {"type": "tool_result", "tool_use_id": g["id"], "content": str(sum(g["input"]["so"]))}
        tin += [{"role": "assistant", "content": r["content"]}, {"role": "user", "content": [kq]}]
s, ngu = MayChuGia((429, {}), goi_ham("cong", {"so": [2, 3]}), noi("Bằng 5.")), []  #: Kịch bản: quá tải, rồi đòi chạy hàm, rồi trả lời.
assert tro_ly(s, "2+3?", ngu.append) == "Bằng 5." and ngu == [2]  #: `ngu.append` là đồng hồ giả: chỉ ghi lại số giây phải chờ, không chờ thật.
print("gặp 429 rồi gọi hàm rồi trả lời: đúng, chờ", ngu, "giây (đồng hồ giả)")
assert s.nhan[2]["messages"][-1]["content"][0]["content"] == "5"  #: Kiểm cả **thứ đã gửi đi**, không chỉ thứ nhận về.
print("gói tin thứ ba mang đúng kết quả hàm")
assert tro_ly(MayChuGia(*[(429, {})] * 9), "?") == "lỗi 429"
print("quá tải mãi: bỏ cuộc đúng lúc")
assert tro_ly(MayChuGia((401, {})), "?") == "lỗi 401"
print("sai khóa: không thử lại")
:::

Bốn tình huống mà ngoài đời phải chờ may mắn mới gặp, ở đây chạy trong một mili giây.

# 7. Lỗi hay gặp
> Test xanh mà sản phẩm đỏ.

:::hoi loi-1 tay
Hàm giả trả về `{"text": "..."}`. API thật trả về `{"content": [{"text": "..."}]}`. Mọi test xanh, chạy thật thì hỏng. Phòng thế nào?
- [x] Hàm giả phải lấy từ response **thật** đã ghi lại, và có test hợp đồng chạy với API thật mỗi đêm :: Hàm giả do bạn tưởng tượng ra thì test chỉ kiểm được trí tưởng tượng.
- [ ] Bỏ hết hàm giả, từ nay mọi test đều gọi API thật để không bao giờ lệch nữa :: Mất tốc độ và mất khả năng thử nhánh lỗi.
- [ ] Viết thêm test đơn vị :: Cùng một hàm giả sai.
:::

:::hoi loi-2
So chính xác thứ có phần thay đổi. In ra gì?
```
import re
a = '{"id": "msg_81", "text": "Paris"}'
b = '{"id": "msg_97", "text": "Paris"}'
sach = lambda s: re.sub(r"msg_\w+", "msg_X", s)
print(a == b, sach(a) == sach(b))
```
- [x] False True :: Mã, ngày giờ, thời gian chạy phải được thay bằng giá trị cố định trước khi so.
- [ ] True True :: id khác nhau.
- [ ] False False :: Sau khi thay thì giống hệt.
:::

# 8. Bài tập
> Bài cuối tìm ra những test lúc xanh lúc đỏ.

:::baitap so-anh-chup hop-dong test-chap-chon
:::

# 9. Kiểm tra
> Nhớ buổi diễn tập chữa cháy.

:::giaithich giai-thich
Ứng dụng của bạn gọi LLM ở khắp nơi. Bộ test nên tổ chức thế nào để vừa nhanh vừa đáng tin?
- Nhiều test đơn vị với hàm giả, kể cả các nhánh lỗi như quá tải, JSON hỏng, bị cắt.
- Test tích hợp dùng băng ghi lại từ response thật, đã xóa khóa và dữ liệu riêng.
- Test hợp đồng kiểm hình dạng response với API thật, chạy mỗi đêm.
- Không so từng chữ câu trả lời của model, chất lượng thì đo bằng bộ đánh giá riêng.
:::

:::hoi kt-1 tay
Vừa sửa prompt hệ thống. Chạy test thì 30 test báo thiếu băng. Đây là chuyện tốt hay xấu?
- [x] Tốt: bộ test nhận ra prompt đã đổi. Ghi lại băng, rồi xem câu trả lời khác đi thế nào trong git diff :: Âm thầm phát lại băng cũ mới là nguy hiểm.
- [ ] Xấu: test phải xanh cả khi prompt đổi. Nên bỏ prompt ra khỏi khóa của băng, để lần sau sửa prompt không test nào bị đỏ nữa :: Khi đó test không còn kiểm prompt nữa.
- [ ] Không liên quan tới prompt :: Khóa băng gồm cả prompt.
:::
