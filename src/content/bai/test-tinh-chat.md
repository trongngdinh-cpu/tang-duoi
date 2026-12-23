---
title: Test bằng tính chất, không bằng ví dụ
phase: 11
order: 1
summary: Bạn chỉ nghĩ ra được mười ca thử. Để máy sinh mười nghìn ca và tìm hộ ca nhỏ nhất làm hỏng code.
pattern: nói điều luôn đúng, để máy đi tìm ngoại lệ
needs: [debug-test, solid]
mainTask: kiem-tinh-chat
lab:
  id: test-tinh-chat
  title: Thu nhỏ ca lỗi
  text: Máy tìm ra một list 12 số làm hỏng code. Rút dần còn 2 số.
videos:
  - "jvwfDdgg93E | Matt Bachmann - Better Testing With Less Code: Property Based Testing With Python - PyCon 2016 | PyCon 2016 | Cả video | Nhiều mẫu tính chất dùng được ngay: đi rồi về, so với bản chậm, luôn đúng. | Hàm nào trong project của bạn có tính chất \"đi rồi về\"?"
sources:
  - "Hypothesis, Quickstart | https://hypothesis.readthedocs.io/en/latest/quickstart.html | Thư viện test tính chất của Python"
  - "Test-Driven Development by Example | https://www.oreilly.com/library/view/test-driven-development/0321146530/ | Vòng đỏ, xanh, dọn dẹp"
---

# 1. Người bán khóa
> "Em đã thử mở bằng mười chìa khác, không mở được. Khóa an toàn!"

:::hoi doan-1 tay
Hàm `cat_doan` có 10 test, tất cả xanh. Ra thật, người dùng dán một văn bản toàn dấu chấm và nó treo. Vì sao test không bắt được?
- [x] Mười ca đó đều do bạn nghĩ ra, và bạn không nghĩ tới ca này :: Người viết code và người viết test cùng một cái đầu thì mù cùng một chỗ.
- [ ] Mười test đó viết sai cả, test đúng thì phải bắt được mọi lỗi :: Cả mười đều đúng.
- [ ] Cần 11 test :: Ca thứ 11 bạn nghĩ ra cũng chưa chắc là ca này.
:::

:::hoi nhac-1 tay
Nhắc bài Viết test. Ba loại ca phải có?
- [x] Bình thường, ở mép, và đầu vào sai :: Hôm nay thêm loại thứ tư: **ngẫu nhiên hàng nghìn ca**, kiểm một điều luôn phải đúng.
- [ ] Ca dễ, ca vừa và ca khó :: Đó là độ khó, không phải loại.
- [ ] Nhanh, chậm, rất chậm :: Không phải.
:::

# 2. Luật cân bằng
> Kế toán không cần biết từng giao dịch. Chỉ cần: tổng thu trừ tổng chi phải bằng số dư.

Bạn không tính trước đáp án cho từng ca, nhưng bạn biết **một điều luôn đúng**: sắp xếp xong thì độ dài không đổi. Nén rồi giải nén thì ra cái cũ. Mã hóa rồi giải mã cũng vậy.

Điều luôn đúng đó gọi là **tính chất**. Có nó rồi thì đầu vào nào cũng thử được, máy tự sinh.

# 3. Năm kiểu tính chất
> Không nghĩ ra tính chất nào thì đi qua danh sách này.

## Test bằng ví dụ có chỗ mù nào

Hàm sắp xếp của bạn có 5 test: `[3, 1, 2]`, `[]`, `[1]`, `[5, 5]`, `[2, 1]`. Xanh hết. Đưa lên chạy thì hỏng với list có 1000 phần tử, hoặc có số âm, hoặc có hai số 0. Test chỉ kiểm những gì **bạn đã nghĩ ra**, mà lỗi thì nằm ở chỗ bạn chưa nghĩ tới.

**Test bằng tính chất** (*property-based testing*): bạn viết một điều luôn đúng, máy sinh ra hàng trăm đầu vào kỳ quặc để tìm cách bác bỏ nó.

:::chay tinh_chat_dau_tien.py
import random
def bo_trung(a):  #: Hàm cần thử: bỏ phần tử trùng, giữ thứ tự. Trong đây có một lỗi.
    ra = []
    for x in a:
        if not ra or x != ra[-1]:  #: Chỉ so với phần tử **ngay trước**.
            ra.append(x)
    return ra
def khong_con_trung(a):  #: Tính chất: kết quả không còn phần tử nào lặp lại.
    kq = bo_trung(a)
    return len(kq) == len(set(kq))
print("ba ví dụ tự nghĩ:", all(khong_con_trung(a) for a in ([], [1, 2], [3, 3])))  #: Xanh hết.
r = random.Random(0)
for lan in range(1000):
    a = [r.randrange(5) for _ in range(r.randrange(6))]  #: Máy tự sinh list ngắn, số nhỏ, để dễ trùng nhau.
    if not khong_con_trung(a):
        print(f"lần thứ {lan + 1}, máy tìm ra:", a, "→", bo_trung(a))
        break
:::


1. **Đi rồi về**: `giai_ma(ma_hoa(x)) == x`.
2. **Bất biến**: độ dài, tổng, tập phần tử không đổi.
3. **Làm hai lần như một lần**: `chuan_hoa(chuan_hoa(x)) == chuan_hoa(x)`.
4. **So với bản chậm mà chắc**: hàm nhanh của bạn phải cho cùng kết quả với ba vòng for.
5. **Đổi đầu vào thì đầu ra đổi theo cách biết trước** (*metamorphic*): thêm một câu không liên quan vào đoạn văn thì nhãn cảm xúc không được đổi.

Kiểu thứ năm là **vàng** với hệ thống AI, nơi hiếm khi biết trước đáp án chính xác. Đổi tên người trong hồ sơ thì điểm chấm không được đổi. Viết thường viết hoa thì câu trả lời không được khác.

**Thu nhỏ** (*shrinking*): tìm được ca hỏng dài 12 phần tử thì chưa dừng. Bỏ bớt từng phần, đổi số to thành số nhỏ, chừng nào vẫn hỏng. Ca `[0, 0]` dễ gỡ hơn hẳn `[91, -4, 0, 17, 0, ...]`.

**Viết test trước** (*TDD*): đỏ (test hỏng vì chưa có code), xanh (viết ít nhất có thể để qua), dọn dẹp. Hợp nhất khi bạn đã biết rõ hàm phải làm gì.

:::hoi vi-sao tay
Test tính chất dùng số ngẫu nhiên. Hôm nay đỏ, chạy lại thì xanh. Xử lý thế nào?
- [ ] Chạy lại vài lần tới khi xanh. Số ngẫu nhiên thì lúc đỏ lúc xanh là bình thường :: Bug vẫn còn đó.
- [x] Ghi lại hạt giống và ca hỏng, thêm ca đó thành một test cố định :: Mọi thư viện tốt đều in ra ca hỏng đã thu nhỏ. Chép nó vào bộ test là không bao giờ tái phạm.
- [ ] Bỏ test ngẫu nhiên :: Nó vừa tìm ra một bug thật.
:::

# 4. Thu nhỏ một ca lỗi
> Hàm lọc trùng bị hỏng khi có hai số giống nhau **không đứng cạnh nhau**.

:::thuat
## Bỏ dần từng khúc
goi: thu(a)
nhap: a = [7, 3, 9, 3, 1, 8, 7, 2] :: Ca đang làm hỏng code
mau: Đã nhỏ sẵn | a=[5, 1, 5]
mau: Dài và nhiều chỗ lặp | a=[4, 4, 2, 6, 2, 9, 4, 1, 6, 3]
kiem: 2 <= len(a) <= 12 and hong(a) :: Từ 2 tới 12 số, và phải có hai số giống nhau không đứng cạnh nhau.
ve: hang a | sang=list(range(i, min(i + khuc, len(a)))) if i is not None else [] | ten=Ca hỏng nhỏ nhất tới giờ, sáng là khúc đang thử bỏ
ve: tu {"thử bỏ còn": str(b), "vẫn hỏng?": kq} | ten=Thử
---
def loc_trung(a): return [x for i, x in enumerate(a) if i == 0 or x != a[i - 1]]
def hong(a): return len(loc_trung(a)) != len(set(a))
#%%
def thu(a):
    a, khuc, i, b, kq = list(a), len(a) // 2, None, None, ""
    while khuc >= 1:
        i = 0
        while i < len(a):
            b = a[:i] + a[i + khuc:]
            kq = "có" if b and hong(b) else "không"  #= Bỏ thử một khúc rồi chạy lại hàm  #: Bỏ {khuc} số từ vị trí {i}, còn {b}.
            if kq == "có":  #= Vẫn hỏng?  #: || Vẫn hỏng: giữ bản ngắn hơn. || Hết hỏng: khúc này cần thiết, trả lại.
                a = b  #= Giữ bản ngắn hơn  #: Ca hỏng giờ còn {len(a)} số.
            else:
                i += khuc
        khuc //= 2  #= Bỏ khúc nhỏ hơn  #: {'Thử bỏ từng ' + str(khuc) + ' số.' if khuc else 'Không bỏ thêm được gì nữa.'}
    i = None
    return a  #: Ca nhỏ nhất: {a}. Nhìn là hiểu: hàm chỉ so với số đứng ngay trước.
:::

# 5. Tự code: máy tìm ngoại lệ
> Sinh, thử, thu nhỏ. Đây là lõi của thư viện Hypothesis.

:::code kiem-tinh-chat
:::

# 6. Trong AI: test biến đổi cho một bộ phân loại
> Không biết nhãn đúng, vẫn tìm được bug.

:::chay test_bien_doi.py
import random
r = random.Random(0)
TOT, XAU = {"tốt", "hay", "thích", "đẹp"}, {"tệ", "dở", "chán", "hỏng"}
def cam_xuc(s):  #: Bộ phân loại cần thử. Trong đây có vài lỗi giấu kín.
    w = s.split()
    d = sum(x in TOT for x in w) - sum(x in XAU for x in w)
    if "không" in w:
        d = -d
    return "tốt" if d > 0 else "xấu" if d < 0 else "giữa"
TU = ["phim", "này", "tốt", "hay", "tệ", "chán", "không", "rất", "đẹp", "diễn", "viên"]
CAU = [" ".join(r.sample(TU, r.randint(3, 6))) for _ in range(300)]  #: 300 câu ngẫu nhiên, **không ai biết nhãn đúng**.
DOI = {  #: Năm cách đổi câu mà cảm xúc **không được** thay đổi.
    "viết hoa chữ đầu": lambda s: s.capitalize(),
    "thêm dấu chấm": lambda s: s + ".",
    "thêm câu vô thưởng vô phạt": lambda s: s + " hôm nay thứ hai",
    "nói lặp lại hai lần": lambda s: s + " " + s,
    "đổi tên phim": lambda s: s.replace("phim", "vở kịch"),
}
for ten, f in DOI.items():
    hong = [s for s in CAU if cam_xuc(f(s)) != cam_xuc(s)]  #: Nhãn đổi theo thì chắc chắn có lỗi, dù không biết nhãn nào mới đúng.
    dong = f"{ten:28} hỏng {len(hong):3}/300"
    if hong:
        ca = min(hong, key=len)  #: Lấy ca ngắn nhất cho dễ đọc.
        dong += f"   ví dụ: '{ca}' là {cam_xuc(ca)}, còn '{f(ca)}' là {cam_xuc(f(ca))}"
    print(dong)
:::

Không câu nào có nhãn đúng, mà vẫn chỉ ra được hai bug: bộ phân loại sợ chữ hoa và sợ dấu chấm.

# 7. Lỗi hay gặp
> Tính chất viết ra mà chẳng kiểm được gì.

:::hoi loi-1 tay
Test: `assert sap_xep(a) == sorted(a)` trong khi `sap_xep` chỉ gọi `sorted`. Giá trị?
- [x] Gần như không: so code với chính nó :: Bản để so phải viết theo cách **khác**. Hoặc kiểm tính chất: mỗi phần tử không lớn hơn phần tử sau, và cùng một đa tập.
- [ ] Rất tốt: so với hàm chuẩn của Python nên bao được mọi trường hợp :: Nó luôn xanh dù cả hai cùng sai.
- [ ] Sai cú pháp :: Chạy được.
:::

:::hoi loi-2
Tính chất quá yếu. In ra gì?
```
def sap_xep(a): return []
def kiem(a):
    b = sap_xep(a)
    return all(x <= y for x, y in zip(b, b[1:]))
print(all(kiem(a) for a in ([3, 1], [2], [5, 5, 1])))
```
- [x] True :: List rỗng luôn "đã sắp xếp". Thiếu tính chất thứ hai: giữ nguyên các phần tử. Thử viết một hàm sai trắng trợn xem test có bắt được không.
- [ ] False :: all của dãy rỗng là True.
- [ ] Báo lỗi :: Không có gì để lỗi.
:::

# 8. Bài tập
> Bài cuối test chính bộ test của bạn: sửa code cho sai, xem có test nào đỏ không.

:::baitap dong-ho-gia test-bien-doi dot-bien
:::

# 9. Kiểm tra
> Nhớ người bán khóa.

:::giaithich giai-thich
Test bằng tính chất khác test bằng ví dụ thế nào? Vì sao nó đặc biệt hợp với hệ thống AI?
- Không viết sẵn đáp án mà nói điều luôn đúng với mọi đầu vào, rồi để máy sinh hàng nghìn ca.
- Tìm được ca hỏng thì máy thu nhỏ lại cho dễ hiểu, và ta thêm nó thành test cố định.
- Các kiểu hay dùng: đi rồi về, bất biến, làm hai lần như một, so với bản chậm, biến đổi đầu vào.
- Với AI thường không biết đáp án chính xác nhưng biết đổi gì thì câu trả lời không được đổi.
:::

:::hoi kt-1 tay
Hàm `cat(van_ban, N)` cắt đoạn. Tính chất nào **sai**?
- [ ] Nối các đoạn không chồng lại thì được văn bản cũ (bỏ qua khoảng trắng) :: Đúng, không được mất chữ nào.
- [ ] Mỗi đoạn không quá N từ :: Đúng theo định nghĩa.
- [x] Số đoạn luôn bằng số từ chia N, làm tròn lên :: Cắt theo câu thì nhiều đoạn không đầy. Tính chất sai làm bạn đi sửa code đang đúng.
:::
