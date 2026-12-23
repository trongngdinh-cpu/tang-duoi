---
title: SOLID và design pattern
phase: 2
order: 12
summary: Năm nguyên tắc nói bằng tiếng thường, và vài khuôn mẫu bạn đã dùng mà chưa biết tên.
pattern: tách lý do thay đổi, phụ thuộc vào giao diện
needs: [ke-thua, cau-truc-project, type-hints]
mainTask: nhieu-nha-cung-cap
videos:
  - "pTB30aXS77U | Uncle Bob's SOLID Principles Made Easy - In Python! | ArjanCodes | Cả video | Sửa một chương trình Python qua từng nguyên tắc. | Nguyên tắc nào trong năm cái bạn thấy hay bị áp dụng quá tay?"
sources:
  - "typing.Protocol | https://typing.python.org/en/latest/spec/protocol.html | Khai báo giao diện mà không cần kế thừa"
  - "Refactoring Guru, Design Patterns | https://refactoring.guru/design-patterns/python | Danh mục các pattern, có ví dụ Python"
---

# 1. Sửa một chỗ, hỏng ba chỗ
> App chat đang gọi OpenAI. Sếp bảo thêm Anthropic.

:::hoi doan-1 tay
Code gọi thẳng `openai.chat(...)` ở 14 file. Việc cần làm là gì?
- [ ] Sửa một file là đủ, vì cả 14 file đều gọi chung một thư viện nên tự nhận thay đổi :: Lời gọi nằm rải ở 14 chỗ.
- [x] Sửa 14 file, và tháng sau thêm nhà cung cấp thứ ba lại sửa 14 file nữa :: Vấn đề không phải là thêm Anthropic. Vấn đề là 14 file **biết quá nhiều** về OpenAI.
- [ ] Viết lại từ đầu :: Không cần. Có cách tách ra dần.
:::

:::hoi nhac-1
Nhắc bài Kế thừa và đa hình. In ra gì?
```
class Meo:
    def keu(self): return "meo"
class Cho:
    def keu(self): return "gâu"
for con in (Meo(), Cho()):
    print(con.keu())
```
- [ ] Báo lỗi vì hai class không cùng cha :: Python chỉ cần object có method `keu`, không cần cùng cha.
- [x] meo, gâu :: Gọi là duck typing. Hôm nay dùng nó để đổi nhà cung cấp mà không sửa nơi gọi.
- [ ] meo, meo :: Mỗi object dùng method của class mình.
:::

# 2. Ổ cắm điện
> Cái đèn không biết điện từ thủy điện hay nhiệt điện. Nó chỉ biết hai lỗ cắm.

Ổ cắm là một **giao diện** (interface): lời hứa về hình dạng, không nói gì về bên trong. Nhờ vậy nhà máy điện đổi được mà không ai phải thay đèn.

Phần lớn SOLID chỉ là học cách đặt ổ cắm đúng chỗ.

# 3. Năm chữ cái
> Đọc như lời khuyên, không phải luật.

- **S, một lý do để thay đổi.** Class vừa tính lương vừa in PDF sẽ phải sửa khi đổi luật lương *và* khi đổi mẫu in. Tách ra.
- **O, thêm thì được, đừng sửa.** Thêm loại mới bằng cách viết class mới, không phải thêm một nhánh `elif` vào hàm cũ.
- **L, con thay được cha.** Chỗ nào dùng được class cha thì dùng được class con mà không hỏng. `Vuong` kế thừa `ChuNhat` nghe hợp lý, nhưng đặt chiều dài mà chiều rộng đổi theo thì code dùng `ChuNhat` sẽ sai.
- **I, giao diện nhỏ.** Đừng bắt máy in thường phải có method `quet()` và `fax()`.
- **D, phụ thuộc vào lời hứa.** Phần quan trọng của app phụ thuộc vào "thứ gì đó biết trả lời", không phụ thuộc vào OpenAI.

:::hoi vi-sao tay
Hàm có 6 nhánh `if loai == ...` để tính phí ship. Khi nào nên tách thành các class?
- [ ] Luôn luôn, vì SOLID nói mỗi class chỉ làm một việc nên cứ thấy `if` là phải tách ra :: Ba nhánh ổn định suốt hai năm thì để yên.
- [x] Khi các nhánh hay được thêm, hoặc cùng dãy `if` đó xuất hiện ở nhiều hàm :: Tách sớm quá cũng là phức tạp thừa. Đợi tới lần thứ ba phải sửa rồi hãy tách.
- [ ] Không bao giờ :: Có lúc nó cứu cả dự án.
:::

## Nhìn tận mắt chữ O và chữ D

:::chay truoc_sau_solid.py
def gui_xau(kenh, chu):  #: **Trước.** Thêm một kênh mới là phải mở hàm này ra sửa, và có thể làm hỏng các kênh cũ.
    if kenh == "email":
        return "email: " + chu
    elif kenh == "sms":
        return "sms: " + chu[:10]
class Email:  #: **Sau.** Mỗi kênh một class, cùng một lời hứa: có method `gui`.
    def gui(self, chu): return "email: " + chu
class SMS:
    def gui(self, chu): return "sms: " + chu[:10]
def bao_tin(cac_kenh, chu):  #: Hàm này không biết tên kênh nào. Nó chỉ cần thứ gì đó `gui` được.
    return [k.gui(chu) for k in cac_kenh]
class Zalo:  #: Thêm kênh mới: viết **thêm**, không sửa dòng nào ở trên.
    def gui(self, chu): return "zalo: " + chu
print(bao_tin([Email(), SMS(), Zalo()], "Mai nghỉ học nhé cả lớp"))
:::

**Đừng áp dụng quá tay.** Một script 50 dòng mà có 6 class và 3 giao diện thì khó đọc hơn bản có `if`. Quy tắc thực dụng: lần thứ nhất cứ viết thẳng, lần thứ hai chịu khó chép, tới lần thứ **ba** cùng một kiểu thay đổi thì mới tách.

# 4. Năm khuôn mẫu hay gặp
> Bạn đã dùng vài cái trong số này rồi.

**Strategy**: đưa cách làm vào như một tham số. `sorted(ds, key=...)` chính là strategy.

**Adapter**: bọc một thứ có hình dạng khác cho vừa ổ cắm của mình. Bọc SDK của từng nhà cung cấp LLM.

**Decorator**: bọc thêm việc mà không sửa bên trong. Bài Decorator ở Phase 1.

**Observer**: có chuyện thì báo cho những ai đã đăng ký. Callback khi train xong một epoch.

**Factory**: một nơi duy nhất quyết định tạo object nào. Đọc file cấu hình, trả về đúng loại model.

Xem các object nối với nhau khi chạy:

:::lab
## Strategy và Adapter
class GiaLap:
    def hoi(self, chu):
        return chu.upper()

class BocNhaKhac:
    def __init__(self, sdk):
        self.sdk = sdk
    def hoi(self, chu):
        return self.sdk({"q": chu})["a"]

class TroLy:
    def __init__(self, llm):
        self.llm = llm
    def tra_loi(self, chu):
        return self.llm.hoi(chu)

print(TroLy(GiaLap()).tra_loi("chao"))
sdk_la = lambda d: {"a": d["q"] + "!"}
print(TroLy(BocNhaKhac(sdk_la)).tra_loi("chao"))
? 17 | chao | chao!
? 19 | CHAO | CHAO!
## Observer
class Train:
    def __init__(self):
        self.nghe = []
    def chay(self):
        for e in range(2):
            loss = 1 / (e + 1)
            for f in self.nghe:
                f(e, loss)

lich_su = []
t = Train()
t.nghe.append(lambda e, l: lich_su.append(l))
t.nghe.append(lambda e, l: print(e, l))
t.chay()
print(lich_su)
? 15 | [1.0] | []
:::

`TroLy` không đổi một chữ nào khi thay nhà cung cấp. Đó là chữ D.

# 5. Tự code: nhiều nhà cung cấp LLM
> Hai SDK giả có hình dạng khác hẳn nhau. Bọc cho chúng giống nhau.

:::code nhieu-nha-cung-cap
:::

# 6. Trong AI: viết được test mà không tốn tiền API
> Phụ thuộc vào lời hứa thì thay bằng đồ giả được.

:::chay test_gia.py
from typing import Protocol
class LLM(Protocol):  #: Lời hứa: bất cứ thứ gì có method `hoi` nhận list tin nhắn, trả về chữ.
    def hoi(self, tin: list[dict]) -> str: ...
def tom_tat(llm: LLM, van_ban: str) -> str:  #: Hàm cần test. LLM được đưa vào từ ngoài.
    """Tóm tắt, ngắn quá thì khỏi gọi LLM."""
    if len(van_ban.split()) < 5:  #: Quy tắc nghiệp vụ: văn bản quá ngắn thì trả lại nguyên, khỏi tốn tiền.
        return van_ban
    return llm.hoi([{"role": "user", "content": "Tóm tắt: " + van_ban}]).strip()  #: `.strip()` vì model hay trả về thừa dấu cách.
class LLMGia:  #: Đồ giả: trả lời theo kịch bản và ghi lại đã bị hỏi gì.
    def __init__(self, tra_loi):
        self.tra_loi = tra_loi
        self.da_nhan = []
    def hoi(self, tin):
        self.da_nhan.append(tin)
        return self.tra_loi
gia = LLMGia("  Trời mưa.  ")
assert tom_tat(gia, "Hôm nay ở Hà Nội trời mưa rất to") == "Trời mưa."  #: Test 1: kết quả đúng, đã cắt dấu cách.
assert len(gia.da_nhan) == 1  #: Test 2: gọi đúng một lần, và prompt có chứa văn bản.
assert "Hà Nội" in gia.da_nhan[0][0]["content"]
assert tom_tat(gia, "Trời mưa") == "Trời mưa"  #: Test 3: văn bản ngắn thì **không gọi thêm** lần nào.
assert len(gia.da_nhan) == 1
print("Cả ba test qua, tốn 0 đồng")
:::

Nếu `tom_tat` tự tạo client OpenAI ở bên trong thì không test được nếu thiếu mạng và API key. Truyền phụ thuộc từ ngoài vào gọi là **dependency injection**, nghe to tát nhưng chỉ là thêm một tham số.

# 7. Lỗi hay gặp
> Áp dụng quá tay cũng là lỗi.

:::hoi loi-1 tay
Junior viết `AbstractUserFactoryProviderInterface` cho một app chỉ có một loại user. Vấn đề là gì?
- [ ] Tên quá dài, đổi thành tên ngắn hơn là ổn :: Tên dài chỉ là triệu chứng.
- [x] Trừu tượng hóa cho một thay đổi chưa ai cần :: Mỗi lớp trung gian là một chỗ người đọc phải nhảy qua. Viết thẳng trước, tách khi có trường hợp thứ hai thật sự.
- [ ] Thiếu decorator :: Thêm nữa chỉ rối hơn.
:::

:::hoi loi-2
Class con làm hỏng lời hứa của class cha. In ra gì?
```
class ChuNhat:
    def __init__(self, a, b): self.a, self.b = a, b
    def dat_dai(self, a): self.a = a
    def dt(self): return self.a * self.b
class Vuong(ChuNhat):
    def __init__(self, a): super().__init__(a, a)
    def dat_dai(self, a): self.a = self.b = a

def keo_gap_doi(h):
    truoc = h.dt()
    h.dat_dai(h.a * 2)
    return h.dt() / truoc
print(keo_gap_doi(ChuNhat(2, 3)), keo_gap_doi(Vuong(2)))
```
- [ ] 2.0 2.0 :: Hàm được viết với lời hứa "chỉ chiều dài đổi", hình vuông không giữ được lời hứa đó.
- [x] 2.0 4.0 :: Vi phạm chữ L. Đừng kế thừa chỉ vì ngoài đời "hình vuông là hình chữ nhật". Hãy hỏi: thay vào có hỏng gì không?
- [ ] Báo lỗi :: Mọi thứ chạy êm, chỉ có kết quả sai.
:::

# 8. Bài tập
> Mỗi bài là một pattern, nhưng đừng gọi tên vội. Giải bài toán trước.

:::baitap tinh-phi-mo-rong bao-tin chuoi-xu-ly
:::

# 9. Kiểm tra
> Chọn một chữ cái bạn thấy có ích nhất.

:::giaithich giai-thich
"Phụ thuộc vào giao diện, đừng phụ thuộc vào thứ cụ thể" nghĩa là gì? Cho ví dụ với LLM.
- Phần chính của app chỉ biết có một thứ có method trả lời câu hỏi.
- Nó không import trực tiếp thư viện của một nhà cung cấp nào.
- Mỗi nhà cung cấp được bọc trong một class có cùng method đó.
- Nhờ vậy đổi nhà cung cấp hoặc thay bằng đồ giả để test mà không sửa phần chính.
:::

:::hoi kt-1 tay
`sorted(ds, key=len)` là ví dụ của pattern nào?
- [x] Strategy :: Cách so sánh được đưa vào từ ngoài, `sorted` không cần biết nó là gì.
- [ ] Observer :: Không ai được báo tin gì cả.
- [ ] Factory :: Không có object nào được tạo theo loại.
:::
