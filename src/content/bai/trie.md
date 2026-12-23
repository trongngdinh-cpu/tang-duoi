---
title: Trie
phase: 3
order: 16
summary: Cây mà mỗi mũi tên là một chữ. Tìm mọi từ bắt đầu bằng "ho" mà không phải xem cả từ điển.
pattern: cây tiền tố
needs: [cay, hash-table]
mainTask: trie-tu-viet
lab:
  id: trie
  title: Trie
  text: Thêm từng từ rồi xem các từ chung phần đầu dùng chung đường đi.
videos:
  - "oobqoCJlHA0 | Implement Trie (Prefix Tree) - Leetcode 208 | NeetCode | Xem sau khi nộp bài chính | Đúng bài chính, vẽ cây rất rõ. | Vì sao mỗi nút cần một cờ đánh dấu hết từ?"
sources:
  - "Byte-Pair Encoding tokenization | https://huggingface.co/learn/llm-course/chapter6/5 | Tokenizer cắt chữ thành các mảnh có trong từ điển"
---

# 1. Gợi ý khi gõ
> Bạn gõ "ho" và điện thoại hiện ra: hoa, học, hoạt, hội.

:::hoi doan-1 tay
Từ điển có 100 000 từ, để trong một **set**. Tìm mọi từ bắt đầu bằng "ho" tốn bao nhiêu?
- [ ] O(1), vì set tìm rất nhanh :: Set chỉ trả lời được "có đúng từ này không". Nó không biết từ nào giống phần đầu.
- [x] Phải xem cả 100 000 từ :: Hash của "ho" không liên quan gì tới hash của "hoa".
- [ ] O(log n) :: Đó là khi có dãy đã xếp và dùng Binary Search.
:::

:::hoi nhac-1
Nhắc bài dict. In ra gì?
```
d = {}
d.setdefault("a", {})["b"] = 1
d.setdefault("a", {})["c"] = 2
print(len(d), len(d["a"]))
```
- [ ] 2 2 :: Cả hai lần đều dùng cùng key "a".
- [x] 1 2 :: Lần hai "a" đã có nên trả về dict cũ, thêm "c" vào đó. Trie viết bằng đúng dòng này.
- [ ] 1 1 :: `setdefault` không thay dict cũ bằng dict mới.
:::

# 2. Đi theo từng chữ cái
> Từ điển giấy có cắt mép theo chữ cái, nhưng lần này cắt ở mọi chữ.

Đứng ở gốc, đi theo mũi tên "h", rồi "o". Mọi từ bắt đầu bằng "ho" đều nằm ở **bên dưới** chỗ bạn đang đứng. Không cần nhìn từ nào khác.

Các từ chung phần đầu dùng chung đoạn đường. "hoa" và "hoạt" đi chung ba bước đầu.

Mỗi nút cần một dấu **hết từ**. Từ điển có "hoạt động" mà không có "hoạ" thì phải phân biệt được: đường đi tồn tại, nhưng không có từ nào kết thúc ở đó.

# 3. So với hash table
> Trie không thay thế set. Nó trả lời câu hỏi khác.

| Câu hỏi | Set | Trie |
|---|---|---|
| Có đúng từ này không | O(độ dài từ) | O(độ dài từ) |
| Có từ nào bắt đầu bằng p | Xem hết từ điển | O(độ dài p) |
| Từ dài nhất khớp phần đầu của văn bản | Thử từng độ dài | Đi một lượt |

Cái giá: tốn bộ nhớ, vì mỗi nút là một dict riêng. Nếu chỉ cần hỏi "có hay không" thì set gọn và nhanh hơn.

## Trie là dict lồng dict

Cách dễ hình dung nhất: mỗi nút là một dict, key là chữ cái, value là nút tiếp theo.

:::chay trie_la_dict.py
import json
cay = {}
for tu in ("ho", "hoa", "ha"):
    nut = cay  #: Mỗi từ đều bắt đầu lại từ gốc.
    for c in tu:
        nut = nut.setdefault(c, {})  #: Có sẵn đường này thì đi theo, chưa có thì mở đường mới. `setdefault` làm cả hai: trả về giá trị đang có, hoặc đặt vào rồi trả về.
    nut["*"] = True  #: Đánh dấu "có một từ kết thúc ở đây".
print(json.dumps(cay))  #: Chữ `h` chỉ xuất hiện một lần dù ba từ đều bắt đầu bằng nó.
:::

Đi theo một chuỗi thì có ba kết quả, và phải phân biệt được:

| Tìm | Đi được không | Có dấu hết từ | Kết luận |
|---|---|---|---|
| `hoa` | Có | Có | Là một từ |
| `h` | Có | Không | Chỉ là phần đầu của từ khác |
| `hi` | Tắc ở `i` | | Không có gì |

Chi phí mỗi thao tác là **độ dài của từ**, không liên quan gì tới việc từ điển có 10 từ hay 10 triệu từ.

# 4. Xem cây lớn lên
> Dấu chấm tròn là nút hết từ.

:::thuat khoa=trie-tu-viet
## Thêm từ và tìm tiền tố
goi: chay(tu, dau)
nhap: tu = ["hoa", "hoc", "ho", "an"] :: Các từ thêm vào
nhap: dau = "ho" :: Phần đầu cần tìm
mau: Không có | dau="hi"
mau: Chung hết | tu=["a", "ab", "abc", "abcd"] | dau="abc"
kiem: 1 <= len(tu) <= 7 and all(1 <= len(t) <= 6 for t in tu) :: Từ 1 tới 7 từ, mỗi từ tối đa 6 chữ.
ve: cay goc | sang=nut | xong=da | ten=Trie, mỗi mũi tên là một chữ
bien: t, c
---
class Nut:
    def __init__(self):
        self.con, self.het = {}, False

def them(goc, t):
    nut = goc  #= Thêm từ: bắt đầu ở gốc
    for c in t:
        if c not in nut.con:
            nut.con[c] = Nut()  #= Chưa có đường cho chữ này thì tạo nút mới  #: "{t}": chưa có đường "{c}", tạo nút mới.
        nut = nut.con[c]  #= Đi theo chữ đó  #: Đi theo chữ "{c}".
    nut.het = True  #= Hết chữ: đánh dấu hết từ  #: Hết từ "{t}", đánh dấu ở đây.

def tim(goc, dau):
    nut = goc  #= Tìm phần đầu: cũng đi từ gốc  #: Tìm các từ bắt đầu bằng "{dau}", đứng ở gốc.
    for c in dau:
        if c not in nut.con:
            return []  #= Không có đường thì không có từ nào  #: Không có đường "{c}". Không từ nào bắt đầu bằng "{dau}".
        nut = nut.con[c]  #: Đi theo "{c}".
    ra, st, da = [], [(nut, dau)], []
    while st:  #= Gom mọi từ nằm bên dưới
        nut, t = st.pop()
        da.append(nut)
        if nut.het:
            ra.append(t)  #: Gặp dấu hết từ: "{t}".
        for c in sorted(nut.con, reverse=True):
            st.append((nut.con[c], t + c))
    return ra  #: Tìm được {len(ra)} từ: {", ".join(ra)}.

def chay(tu, dau):
    goc = Nut()
    for t in tu:
        them(goc, t)
    return tim(goc, dau)
:::

Đi tới "ho" chỉ tốn 2 bước, dù từ điển có bao nhiêu từ. Sau đó chỉ tốn thời gian cho các từ **thật sự** khớp.

# 5. Tự viết trie
> Nút là một dict các con và một cờ. Ba hàm, mỗi hàm vài dòng.

:::code trie-tu-viet
:::

# 6. Trong AI: cắt chữ thành token
> Luôn lấy mảnh dài nhất có trong từ điển.

:::chay cat_token.py
HET = "*"  #: Key đặc biệt báo hết từ.
def dung(tu_dien):  #: Dựng trie từ danh sách mảnh.
    goc = {}
    for t in tu_dien:
        nut = goc
        for c in t:
            nut = nut.setdefault(c, {})  #: Đi theo hoặc mở đường.
        nut[HET] = t  #: Cất luôn cả mảnh vào nút, lúc tìm khỏi phải ghép lại.
    return goc

def cat(goc, s):  #: Cắt chuỗi `s` thành các mảnh.
    i, ra = 0, []  #: `i` là chỗ đang đứng trong chuỗi.
    while i < len(s):
        nut, tot = goc, s[i]  #: Về lại gốc. Tạm coi mảnh tốt nhất là một chữ cái, phòng khi không khớp gì.
        for c in s[i:]:
            if c not in nut:  #: Hết đường, không mảnh nào dài hơn nữa.
                break
            nut = nut[c]  #: Đi tiếp một bước.
            tot = nut.get(HET, tot)  #: Nút này có đánh dấu hết từ thì nhớ mảnh đó. Đi càng xa mảnh càng dài, nên lần nhớ cuối cùng là mảnh dài nhất.
        ra.append(tot)
        i += len(tot)  #: Nhảy qua mảnh vừa lấy.
    return ra

goc = dung(["un", "believ", "able", "believe", "a", "b"])
print(cat(goc, "unbelievable"))
:::

Để ý kết quả: từ điển có cả "believe" và "believ", nó lấy mảnh dài hơn, nên phần còn lại là "able" bị cắt thành thứ khác. Cách cắt tham lam này tên là *longest match*, dùng trong WordPiece của BERT. Các model GPT dùng BPE, bạn sẽ tự viết ở Phase 7.

# 7. Lỗi hay gặp
> Dấu hết từ, luôn là dấu hết từ.

:::hoi loi-1
In ra gì?
```
goc = {}
for t in ["hoa"]:
    nut = goc
    for c in t:
        nut = nut.setdefault(c, {})

def co(t):
    nut = goc
    for c in t:
        if c not in nut:
            return False
        nut = nut[c]
    return True

print(co("ho"))
```
- [ ] False :: Từ điển đúng là không có "ho", nhưng hàm này không biết điều đó.
- [x] True :: Có đường đi h → o vì "hoa" đi qua đó. Thiếu dấu hết từ nên không phân biệt được từ với phần đầu của từ.
- [ ] Báo KeyError :: Đã kiểm tra `c not in nut` trước khi đi.
:::

:::hoi loi-2 tay
Thêm từ "hoa" vào trie đã có "hoa". Phải làm gì đặc biệt?
- [x] Không gì cả :: Đi hết đường cũ rồi đánh dấu lại một nút đã đánh dấu. Muốn đếm số lần thì thay cờ bằng một số đếm.
- [ ] Phải xóa từ cũ trước :: Không cần, đường đi dùng chung.
- [ ] Báo lỗi vì trùng :: Trie không cấm trùng.
:::

# 8. Bài tập
> Bài khó ghép trie với đệ quy.

:::baitap dau-chung-dai-nhat goi-y tim-co-dau-cham
:::

# 9. Kiểm tra
> Nghĩ về câu hỏi mà mỗi cấu trúc trả lời được.

:::giaithich giai-thich
Khi nào nên dùng trie thay vì set?
- Set chỉ biết một từ có mặt hay không.
- Trie trả lời được câu hỏi về phần đầu của từ: có từ nào bắt đầu bằng thế này, đó là những từ nào, mảnh dài nhất khớp là gì.
- Thời gian phụ thuộc độ dài phần đầu, không phụ thuộc số từ trong từ điển.
- Đổi lại trie tốn bộ nhớ hơn.
:::

:::hoi kt-1 tay
Từ điển có n từ, mỗi từ dài tối đa L. Kiểm tra một từ có trong trie tốn bao nhiêu?
- [ ] O(n) :: Không phải xem từng từ.
- [ ] O(log n) :: Không có bước chia đôi nào.
- [x] O(L) :: Đi mỗi chữ một bước, không liên quan tới n.
:::
