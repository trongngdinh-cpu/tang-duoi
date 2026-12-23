---
title: Stack
phase: 3
order: 7
summary: Vào sau ra trước. Dùng để nhớ những việc đang dở, và tìm phần tử lớn hơn gần nhất trong O(n).
pattern: stack, monotonic stack
needs: [mang-dong, de-quy]
mainTask: ngoac-hop-le
lab:
  id: stack
  title: Stack
  text: Kiểm tra dấu ngoặc và tìm ngày ấm hơn, xem stack đầy lên rồi vơi đi.
videos:
  - "WTzjTskDFMg | Valid Parentheses - Stack - Leetcode 20 - Python | NeetCode | Xem sau khi nộp bài chính | Ngắn, đúng bài chính. | Vì sao gặp dấu đóng mà stack rỗng thì sai ngay?"
sources:
  - "Data Structures, Using Lists as Stacks | https://docs.python.org/3/tutorial/datastructures.html | append và pop ở cuối list là đủ làm một stack"
---

# 1. Đóng ngoặc theo thứ tự nào
> Đọc chuỗi `( [ { } ] )` từ trái sang.

:::hoi doan-1 tay
Khi gặp dấu đóng, nó phải khớp với dấu mở nào?
- [ ] Dấu mở đầu tiên :: Vậy thì `}` phải khớp với `(`, sai ngay.
- [x] Dấu mở gần nhất chưa được đóng :: Cái mở sau cùng phải đóng trước tiên. Đó là thứ tự của stack.
- [ ] Dấu mở nào cũng được, miễn đủ số lượng :: `([)]` đủ số lượng nhưng vẫn sai.
:::

:::hoi nhac-1 tay
Nhắc bài đệ quy. Khi `f(3)` gọi `f(2)`, rồi `f(2)` gọi `f(1)`, lần gọi nào kết thúc trước?
- [ ] `f(3)`, vì được gọi trước :: Nó phải chờ các lần gọi bên trong.
- [x] `f(1)`, vì được gọi sau cùng :: Vào sau ra trước. Chỗ Python giữ các lần gọi hàm tên là call stack.
- [ ] Cả ba cùng lúc :: Chỉ có một lần gọi đang chạy tại mỗi thời điểm.
:::

# 2. Chồng đĩa
> Đĩa rửa xong đặt lên trên cùng, lấy ra dùng cũng lấy từ trên cùng.

Stack chỉ có hai thao tác chính, đều ở **một đầu**:

- **push:** đặt lên trên. Trong Python là `st.append(x)`.
- **pop:** lấy cái trên cùng. Trong Python là `st.pop()`.

Muốn xem cái trên cùng mà chưa lấy thì dùng `st[-1]`. Cả ba đều O(1), vì đều làm ở cuối list.

# 3. Dùng khi nào
> Khi việc mới chen ngang, và phải xong việc mới thì mới quay lại việc cũ.

- Nút Hoàn tác trong trình soạn thảo: bỏ thao tác gần nhất trước.
- Nút Lùi của trình duyệt.
- Lời gọi hàm lồng nhau.
- Dấu ngoặc, thẻ HTML, JSON lồng nhau.

Có một dạng nữa ít ai nghĩ ra: **stack giữ những phần tử còn đang chờ câu trả lời**. Ví dụ "ngày nào tiếp theo ấm hơn hôm nay". Mỗi ngày chờ trong stack cho tới khi một ngày ấm hơn xuất hiện. Gọi là *monotonic stack*, vì các số trong stack luôn giảm dần.

## Làm thử bằng tay: dấu ngoặc

Chuỗi `{[()]}`. Gặp dấu mở thì đặt lên, gặp dấu đóng thì lấy ra và so:

| Đọc | Làm gì | Stack sau đó |
|---|---|---|
| `{` | đặt lên | `{` |
| `[` | đặt lên | `{ [` |
| `(` | đặt lên | `{ [ (` |
| `)` | lấy ra `(`, khớp | `{ [` |
| `]` | lấy ra `[`, khớp | `{` |
| `}` | lấy ra `{`, khớp | rỗng |

Vì sao phải là stack? Vì dấu đóng luôn ứng với dấu mở **gần nhất** chưa đóng. "Gần nhất" chính là "trên cùng".

Có ba kiểu hỏng, và phải bắt được cả ba: lấy ra không khớp như `(]`, không còn gì để lấy như `)`, và đọc hết mà stack còn đồ như `(`.

:::chay hoan_tac.py
van_ban, lich_su = "", []  #: `lich_su` là stack giữ các trạng thái cũ.
def go(chu):
    global van_ban
    lich_su.append(van_ban)  #: Trước khi đổi, cất trạng thái hiện tại lên trên cùng.
    van_ban += chu
def hoan_tac():
    global van_ban
    if lich_su:  #: Hết lịch sử thì không làm gì. Quên dòng này, bấm Hoàn tác quá tay là chương trình chết.
        van_ban = lich_su.pop()  #: Lấy lại trạng thái **mới nhất** đã cất.
go("Xin "); go("chào "); go("cha")
print(repr(van_ban))
hoan_tac()
print(repr(van_ban))
:::

# 4. Xem stack đầy lên và vơi đi
> Phần tử trên cùng có màu đậm.

:::thuat khoa=ngoac-hop-le
## Dấu ngoặc
goi: hop_le(s)
nhap: s = "([]{})" :: Chuỗi ngoặc
mau: Đóng nhầm loại | s="([)]"
mau: Thiếu dấu đóng | s="(("
mau: Đóng khi chưa mở | s="())"
mau: Rỗng | s=""
kiem: len(s) <= 16 and all(c in "()[]{}" for c in s) :: Chỉ nhập dấu ngoặc, tối đa 16 dấu.
ve: day s | tro=i | sang=i | ten=Chuỗi
ve: chong st | ten=Stack các dấu đang mở
---
def hop_le(s):
    cap, st = {")": "(", "]": "[", "}": "{"}, []  #= Stack rỗng
    for i, c in enumerate(s):
        if c not in cap:
            st.append(c)  #= Dấu mở: đặt lên stack  #: Dấu mở "{c}", đặt lên stack để chờ dấu đóng.
        else:
            if not st or st[-1] != cap[c]:  #= Dấu đóng: so với cái trên cùng  #: Dấu đóng "{c}" cần "{cap[c]}" ở trên cùng, trên cùng đang là {st[-1] if st else "không có gì"}. || Không khớp. || Khớp.
                return False  #= Không khớp thì sai  #: Sai, dừng luôn.
            st.pop()  #= Khớp thì lấy ra  #: Lấy ra. Stack còn {len(st)} dấu.
    return not st  #= Hết chuỗi: stack phải rỗng  #: Hết chuỗi, stack còn {len(st)} dấu. Kết quả: {not st}.
## Ngày ấm hơn tiếp theo
goi: am_hon(nhiet)
nhap: nhiet = [30, 28, 27, 29, 32, 26] :: Nhiệt độ từng ngày
mau: Lạnh dần | nhiet=[32, 31, 30, 29]
mau: Ấm dần | nhiet=[26, 27, 28, 29]
kiem: 1 <= len(nhiet) <= 14 :: Nhập từ 1 tới 14 số.
ve: cot nhiet | tro=i | sang=i | xong=st | ten=Nhiệt độ, viền đôi là ngày đang chờ
ve: chong [f"ngày {k}: {nhiet[k]} độ" for k in st] | ten=Stack các ngày đang chờ
ve: day cho | ten=Phải chờ mấy ngày
do: nhiet = list(range(n, 0, -1)) | 1,2,4,8,16,32,64
---
def am_hon(nhiet):
    cho, st = [0] * len(nhiet), []
    for i, t in enumerate(nhiet):
        while st and nhiet[st[-1]] < t:  #+ so sánh  #: Ngày {i} là {t} độ. Trên cùng stack là {f"ngày {st[-1]}, {nhiet[st[-1]]} độ" if st else "không còn ai"}. || Ấm hơn, ngày đó có câu trả lời. || Chưa giúp được ai nữa.
            j = st.pop()
            cho[j] = i - j  #: Ngày {j} chờ {i - j} ngày. Lấy ra khỏi stack.
        st.append(i)  #: Ngày {i} vào stack, chờ một ngày ấm hơn {t} độ.
    return cho  #: Ai còn trong stack thì không bao giờ có ngày ấm hơn, giữ số 0.
:::

Ở bài thứ hai, mỗi ngày vào stack đúng một lần và ra nhiều nhất một lần. Vì vậy dù có `while` lồng trong `for`, tổng chi phí là O(n).

# 5. Tự code: dấu ngoặc hợp lệ
> Có ba cách để sai. Kể ra đủ cả ba trước khi viết.

:::code ngoac-hop-le
:::

# 6. Trong AI: JSON do LLM viết dở
> Khi streaming, bạn nhận được JSON chưa đóng hết ngoặc.

:::chay va_json.py
import json
def va(doan):
    """Đóng nốt những dấu còn mở để đọc được JSON đang viết dở."""
    st = []  #: Stack các dấu **đóng** đang cần, cái cần đóng trước nằm trên cùng.
    trong_chuoi = False  #: Đang ở giữa hai dấu nháy thì mọi dấu ngoặc chỉ là chữ bình thường.
    thoat = False  #: Vừa gặp dấu `\` thì ký tự kế tiếp không có ý nghĩa đặc biệt.
    for c in doan:
        if trong_chuoi:  #: Đang trong chuỗi: chỉ quan tâm tới dấu thoát và dấu nháy đóng.
            if thoat:
                thoat = False
            elif c == "\\":
                thoat = True
            elif c == '"':
                trong_chuoi = False
        elif c == '"':
            trong_chuoi = True
        elif c == "{":  #: Gặp dấu mở thì ghi sẵn dấu đóng tương ứng.
            st.append("}")
        elif c == "[":
            st.append("]")
        elif c in "}]":  #: Gặp dấu đóng thì bỏ cái đang chờ trên cùng.
            st.pop()
    dong_nhay = '"' if trong_chuoi else ""  #: Đang dở một chuỗi thì phải đóng nháy trước tiên.
    return doan + dong_nhay + "".join(reversed(st))  #: Rồi đóng từ trong ra ngoài, tức là đọc stack từ trên xuống.
for doan in ('{"ten": "An", "mon": ["Py', '{"ten": "An", "mon": ["Python", "Toán"'):
    print(json.loads(va(doan)))
:::

Giao diện hiện dần kết quả của LLM thường làm đúng như vậy: stack nhớ những dấu còn mở, đóng nốt theo thứ tự ngược lại rồi đọc thử.

# 7. Lỗi hay gặp
> Stack rỗng là nơi hay quên nhất.

:::hoi loi-1
In ra gì?
```
def hop_le(s):
    st = []
    for c in s:
        if c == "(":
            st.append(c)
        else:
            st.pop()
    return True

print(hop_le("(("))
```
- [x] True :: Quên kiểm tra stack ở cuối. Hai dấu mở vẫn còn đang chờ. Phải `return not st`.
- [ ] False :: Hàm này không bao giờ trả về False.
- [ ] Báo IndexError :: Lỗi đó chỉ có khi gặp `)` lúc stack rỗng, ví dụ `"())"`.
:::

:::hoi loi-2 tay
Làm stack bằng `ds.insert(0, x)` và `ds.pop(0)` thì sao?
- [ ] Sai kết quả :: Kết quả vẫn đúng, vì vẫn vào và ra ở cùng một đầu.
- [x] Đúng nhưng chậm, mỗi thao tác O(n) :: Đầu list là chỗ đắt nhất. Làm ở cuối thì O(1).
- [ ] Nhanh hơn vì khỏi dời phần tử :: Ngược lại, thêm ở đầu phải dời tất cả.
:::

# 8. Bài tập
> Hỏi trước: cái gì đang chờ, và chờ cái gì?

:::baitap bo-chu-canh-nhau tinh-bieu-thuc hinh-chu-nhat-lon-nhat
:::

# 9. Kiểm tra
> Nói bằng lời của bạn.

:::giaithich giai-thich
Trong bài ngày ấm hơn, vì sao các nhiệt độ trong stack luôn giảm dần từ đáy lên đỉnh?
- Trước khi một ngày vào stack, mọi ngày lạnh hơn nó ở trên cùng đã bị lấy ra.
- Vậy lúc nó vào, cái ngay dưới nó phải ấm hơn hoặc bằng.
- Điều này đúng ở mỗi lần thêm, nên cả stack luôn giảm dần.
:::

:::hoi kt-1
In ra gì?
```
st = []
for x in [1, 2, 3]:
    st.append(x)
st.pop()
st.append(9)
print(st)
```
- [ ] [9, 2, 3] :: `pop` lấy ở cuối, không phải ở đầu.
- [x] [1, 2, 9] :: Lấy 3 ra rồi đặt 9 lên trên cùng.
- [ ] [1, 2, 3, 9] :: Số 3 đã bị lấy ra trước đó.
:::
