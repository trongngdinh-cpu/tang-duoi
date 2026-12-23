---
title: Tokenizer và BPE
phase: 7
order: 2
summary: LLM không đọc chữ cái cũng không đọc từ. Tự train một tokenizer giống của GPT, và hiểu vì sao tiếng Việt tốn token hơn.
pattern: gộp cặp hay gặp nhất, lặp lại
needs: [xu-ly-van-ban, heap]
mainTask: bpe
lab:
  id: bpe
  title: BPE gộp từng cặp
  text: Gõ một câu có từ lặp lại, xem các mảnh lớn dần lên.
videos:
  - "zduSFxRajkE | Let's build the GPT Tokenizer | Andrej Karpathy | Xem sau khi nộp bài 5, ít nhất phần viết train và encode | Tự viết lại đúng tokenizer của GPT-4, kèm mọi chuyện kỳ quặc nó gây ra. | Vì sao LLM kém đếm chữ cái?"
sources:
  - "Neural Machine Translation of Rare Words with Subword Units | https://arxiv.org/abs/1508.07909 | Bài báo đưa BPE vào NLP"
  - "minbpe | https://github.com/karpathy/minbpe | Mã nguồn BPE gọn để đọc"
---

# 1. Có mấy chữ r trong strawberry
> Một câu trẻ con trả lời được mà LLM từng trả lời sai.

:::hoi doan-1 tay
Vì sao một model viết được luận văn lại đếm sai chữ cái?
- [ ] Nó giỏi viết nhưng chưa được dạy đếm. Thêm vài nghìn bài tập đếm chữ cái vào dữ liệu train là hết sai :: Nó đếm được nhiều thứ khác.
- [x] Nó chưa từng **nhìn thấy** chữ cái, chỉ thấy vài số hiệu ứng với các mảnh như "str", "aw", "berry" :: Giống như hỏi bạn: từ "mèo" có bao nhiêu nét bút? Bạn đọc nó như một khối.
- [ ] Từ đó quá hiếm :: Đây là từ thông dụng.
:::

:::hoi nhac-1 tay
Nhắc bài Embedding. Bảng có một hàng cho mỗi token. Nếu mỗi từ tiếng Anh, tiếng Việt, tên riêng, lỗi chính tả đều là một token thì sao?
- [ ] Rất tốt, vì mỗi từ có một vector riêng nên model hiểu được mọi từ, kể cả từ mới :: Từ mới xuất hiện ngày mai thì chịu.
- [x] Bảng khổng lồ, từ hiếm hầu như không được học, từ mới thì không có số hiệu :: Vì vậy cần đơn vị nhỏ hơn từ.
- [ ] Không khác gì :: Bảng tăng từ 50 nghìn lên hàng triệu hàng.
:::

# 2. Viết tắt khi ghi bài
> Bạn viết "không" nhiều quá nên tự nghĩ ra "ko".

Cặp nào viết đi viết lại thì đặt cho nó một ký hiệu. Rồi ký hiệu mới lại đi chung với ký hiệu khác, đặt tiếp. Từ hiếm thì vẫn viết đủ từng chữ.

BPE làm đúng như vậy: bắt đầu từ từng byte, tìm **cặp đứng cạnh nhau nhiều nhất**, gộp thành token mới, lặp lại vài chục nghìn lần.

# 3. Hai thuật toán
> Train một lần, dùng mãi mãi.

## Vì sao không tách theo từ, cũng không theo ký tự

| Cách tách | Được | Mất |
|---|---|---|
| Theo từ | Mỗi token có nghĩa trọn vẹn | Từ điển hàng triệu mục, gặp từ mới là bó tay |
| Theo ký tự | Từ điển nhỏ, không bao giờ gặp thứ lạ | Câu dài gấp 5 lần, model phải học ghép chữ |
| **BPE** | Từ hay gặp là một token, từ hiếm thì tách nhỏ | Cách tách đôi khi kỳ lạ |

## Tính tay một lần

Chuỗi `la la lan`, viết dấu cách là `_`. Bắt đầu: `l a _ l a _ l a n`.

Đếm các cặp kề nhau: `l a` 3 lần, `a _` 2 lần, `_ l` 2 lần, `a n` 1 lần.

1. Gộp `l a` thành **X**: `X _ X _ X n`. Từ 9 token còn 6.
2. Đếm lại: `X _` 2 lần, `_ X` 2 lần, `X n` 1 lần. Hòa thì cần một luật cố định, ví dụ lấy cặp gặp trước. Gộp `X _` thành **Y**: `Y Y X n`.

Đếm **lại từ đầu** sau mỗi lần gộp, vì các cặp cũ có thể đã biến mất.


**Train**, cần tới $V$ token:

1. Bắt đầu với 256 token, mỗi byte một token.
2. Đếm mọi cặp kề nhau.
3. Cặp nhiều nhất thành token mới, thay ở mọi nơi. Ghi lại **thứ tự** gộp.
4. Lặp lại $V - 256$ lần.

**Mã hóa** một câu mới: áp dụng các phép gộp theo **đúng thứ tự đã học**, cặp được học sớm thì gộp trước.

Bắt đầu từ byte nên **không bao giờ có ký tự lạ**: emoji, chữ Hán hay file hỏng đều viết được bằng 256 byte.

**Tiếng Việt thiệt ở đâu?** Tokenizer học trên dữ liệu phần lớn là tiếng Anh. "the" là một token. "ế" là 3 byte, nếu ít gặp thì tốn nhiều token. Cùng nội dung, tiếng Việt có thể tốn token hơn: trả tiền nhiều hơn, chậm hơn, và context window chứa được ít hơn. Các tokenizer mới hơn đã đỡ hơn nhiều.

**Chọn cỡ bảng**: lớn thì câu ngắn lại nhưng bảng embedding phình ra và token hiếm học kém. GPT-2 dùng 50 257, các model mới dùng 100 tới 260 nghìn.

:::hoi vi-sao tay
Vì sao " hello" (có khoảng trắng phía trước) và "hello" thường là hai token khác nhau?
- [ ] Đó là lỗi của tokenizer, các bản mới đã sửa để hai chữ này cho ra cùng một số hiệu :: Cố ý.
- [x] Khoảng trắng được gắn vào đầu từ, để ghép lại không mất gì và không tốn token riêng cho nó :: Hệ quả: prompt có dấu cách thừa ở cuối làm model bối rối, vì token tiếp theo thường **bắt đầu** bằng dấu cách.
- [ ] Vì chữ hoa chữ thường :: Ở đây cả hai đều viết thường.
:::

# 4. Gộp từng cặp
> Bắt đầu từ từng ký tự cho dễ nhìn. Máy thật bắt đầu từ byte.

:::thuat khoa=bpe
## BPE
goi: train(chu, so_lan)
nhap: chu = "ngang ngang ngon ngang" :: Văn bản
nhap: so_lan = 5 :: Số lần gộp
mau: Tiếng Việt có dấu | chu="không khí không khô"
mau: Không có gì lặp | chu="abcdefg"
mau: Chồng chéo | chu="aaaaaaaa" | so_lan=3
kiem: 2 <= len(chu) <= 32 and 1 <= so_lan <= 8 :: 2 tới 32 ký tự, tối đa 8 lần gộp.
ve: hang [m.replace(" ", "␣") for m in manh] | sang=vua_gop | ten=Các mảnh hiện tại
ve: tu {a.replace(" ", "␣") + " + " + b.replace(" ", "␣"): v for (a, b), v in top} | ten=Các cặp hay gặp nhất
ve: hang [m.replace(" ", "␣") for m in luat] | ten=Token mới, theo thứ tự học được
nhan: so_manh = len(manh)
---
#%%
from collections import Counter
def train(chu, so_lan):
    manh, luat, top, vua_gop = list(chu), [], [], []
    for lan in range(so_lan):  #= Lặp lại nhiều lần
        dem = Counter(zip(manh, manh[1:]))
        top, vua_gop = dem.most_common(5), []  #= Đếm mọi cặp đứng cạnh nhau  #: Lần {lan + 1}: {len(manh)} mảnh. Cặp nhiều nhất: "{top[0][0][0]}" + "{top[0][0][1]}", {top[0][1]} lần.
        (a, b), n = top[0]
        if n < 2:  #= Không cặp nào lặp lại thì dừng  #: || Không cặp nào gặp quá một lần, gộp nữa cũng vô ích. || Cặp này lặp lại {n} lần, gộp nó.
            break
        moi, i = [], 0
        while i < len(manh):
            if i + 1 < len(manh) and (manh[i], manh[i + 1]) == (a, b):
                vua_gop.append(len(moi))
                moi.append(a + b)
                i += 2
            else:
                moi.append(manh[i])
                i += 1
        manh = moi
        luat.append(a + b)  #= Gộp cặp đó ở mọi nơi, ghi lại luật  #: "{a}" + "{b}" thành token mới "{a + b}". Còn {len(manh)} mảnh.
    top = vua_gop = []
    return luat  #: Từ {len(chu)} ký tự còn {len(manh)} token, với {len(luat)} luật gộp.
:::

# 5. Tự code: tokenizer của bạn
> Train, mã hóa, giải mã. Ba hàm, dùng được cho mọi ngôn ngữ.

:::code bpe
:::

# 6. Trong AI: train trên Truyện Kiều thu nhỏ
> Xem tokenizer tự tìm ra các âm tiết tiếng Việt.

:::chay bpe_tieng_viet.py
from collections import Counter
tho = """trăm năm trong cõi người ta, chữ tài chữ mệnh khéo là ghét nhau. trải qua một cuộc bể dâu,
những điều trông thấy mà đau đớn lòng. lạ gì bỉ sắc tư phong, trời xanh quen thói má hồng đánh ghen.
cảo thơm lần giở trước đèn, phong tình có lục còn truyền sử xanh.""" * 3
ids = list(tho.encode())  #: `encode` đổi chuỗi thành các byte, mỗi byte là một số từ 0 tới 255.
bang = {i: bytes([i]) for i in range(256)}  #: Bảng tra: token nào ứng với những byte nào. Lúc đầu mỗi token một byte.
goc = len(ids)
for moi in range(256, 400):  #: Token mới được đánh số từ 256 trở đi.
    dem = Counter(zip(ids, ids[1:]))  #: Ghép mỗi token với token liền sau, rồi đếm.
    (a, b), n = dem.most_common(1)[0]
    if n < 4:  #: Cặp nhiều nhất mà còn hiếm thì dừng, gộp thêm chẳng lợi gì.
        break
    ra, i = [], 0
    while i < len(ids):  #: Đi từ trái sang, gặp đúng cặp thì thay bằng token mới và nhảy hai bước.
        if i + 1 < len(ids) and (ids[i], ids[i + 1]) == (a, b):
            ra.append(moi)
            i += 2
        else:
            ra.append(ids[i])
            i += 1
    ids = ra
    bang[moi] = bang[a] + bang[b]  #: Token mới là hai mẩu byte nối lại.
print(f"{len(tho)} ký tự = {goc} byte → {len(ids)} token")
print("token học đầu tiên:", [bang[i] for i in range(256, 262)])  #: Vài token đầu là mẩu byte dở dang của chữ có dấu, chưa đọc được.
dai = sorted(bang, key=lambda i: -len(bang[i]))[:8]
print("token dài nhất:", [bang[i].decode(errors="replace") for i in dai])  #: `errors="replace"` in dấu � thay vì báo lỗi khi mẩu byte không thành chữ.
print("tiếng Anh:", len("hello world".encode()), "byte, tiếng Việt:", len("xin chào thế giới".encode()), "byte cho", len("xin chào thế giới"), "ký tự")
:::

Token đầu tiên học được là những mảnh **byte** chung của các chữ có dấu, in ra không phải ký tự nào cả. Đó là lý do khi model sinh từng token, đôi lúc bạn thấy dấu � nhấp nháy.

# 7. Lỗi hay gặp
> Nhiều chuyện kỳ lạ của LLM bắt nguồn từ đây.

:::hoi loi-1
Giải mã từng token rồi nối lại. In ra gì?
```
b = "ế".encode()
print(b.decode(), b[:2].decode(errors="replace") + b[2:].decode(errors="replace"))
```
- [ ] ế ế :: Cắt ngang ba byte của một chữ thì mỗi nửa không giải mã được.
- [x] ế �� :: Phải nối **byte** trước rồi mới giải mã. Khi stream chữ ra màn hình, giữ lại các byte lẻ cho tới khi đủ.
- [ ] Báo lỗi :: Có `errors="replace"` nên không báo.
:::

:::hoi loi-2 tay
Fine-tune model A nhưng dùng tokenizer của model B, cỡ bảng bằng nhau nên không báo lỗi. Kết quả?
- [ ] Hơi kém đi một chút, vì hai tokenizer cắt từ khác nhau ở vài chỗ :: Kém hoàn toàn.
- [x] Model đọc ra toàn từ vô nghĩa vì số hiệu trỏ tới các mảnh khác :: Tokenizer và trọng số là một cặp. Luôn lưu và nạp chúng cùng nhau.
- [ ] Tự thích nghi sau vài bước :: Coi như phải train lại từ đầu.
:::

# 8. Bài tập
> Bài cuối làm cho BPE nhanh lên hàng trăm lần.

:::baitap uoc-luong-token stream-giai-ma bpe-nhanh
:::

# 9. Kiểm tra
> Nhớ cách bạn tự nghĩ ra chữ viết tắt.

:::giaithich giai-thich
BPE được train thế nào? Vì sao nó không bao giờ gặp từ lạ?
- Bắt đầu từ 256 byte, lặp lại việc gộp cặp kề nhau hay gặp nhất thành token mới.
- Từ thông dụng thành một token, từ hiếm được ghép từ nhiều mảnh nhỏ.
- Mã hóa câu mới bằng cách áp dụng các luật gộp theo đúng thứ tự đã học.
- Mọi văn bản đều viết được bằng byte nên cùng lắm là tốn nhiều token, không bao giờ thiếu.
:::

:::hoi kt-1 tay
Vì sao phải lưu **thứ tự** các luật gộp chứ không chỉ danh sách token?
- [x] Cùng một chuỗi có nhiều cách cắt, thứ tự quyết định cách nào, và model đã học theo đúng cách đó :: Cắt khác đi thì vẫn giải mã ra đúng chữ, nhưng model nhìn thấy một câu lạ.
- [ ] Để giải mã được: không có thứ tự thì từ số hiệu token không ghép lại thành chữ ban đầu được nữa :: Giải mã chỉ cần bảng token.
- [ ] Để tiết kiệm bộ nhớ :: Lưu thêm thứ tự thì tốn thêm.
:::
