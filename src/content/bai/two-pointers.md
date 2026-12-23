---
title: Two Pointers
phase: 3
order: 3
summary: Hai chỉ số cùng đi trên một dãy. Mỗi bước loại được cả một loạt cặp mà không cần thử.
pattern: hai con trỏ ngược chiều, cùng chiều
needs: [mang-dong, hash-table]
mainTask: doi-xung-bo-dau
lab:
  id: two-pointers
  title: Two Pointers
  text: Tìm hai số có tổng k trên dãy đã xếp, và tìm hai cột chứa nhiều nước nhất.
videos:
  - "jJXJ16kPFWg | Valid Palindrome - Leetcode 125 - Python | NeetCode | Xem sau khi nộp bài chính | Đúng bài bạn vừa làm, kèm cách bỏ qua ký tự không cần. | Vì sao vòng while bên trong cũng phải kiểm tra trái nhỏ hơn phải?"
sources:
  - "Two Sum II | https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/ | Bài gốc của minh họa tổng bằng k"
---

# 1. Bỏ được bao nhiêu cặp
> Dãy tăng dần: 1, 3, 4, 6, 9, 11. Cần tìm hai số có tổng bằng 10.

:::hoi doan-1 tay
Bạn thử cặp ngoài cùng: 1 + 11 = 12, lớn hơn 10. Kết luận được gì?
- [ ] Chỉ biết cặp (1, 11) không đúng :: Bạn đang bỏ phí việc dãy đã xếp.
- [x] Số 11 không ghép được với ai cả :: 1 là số nhỏ nhất mà cộng 11 còn quá lớn, thì mọi số khác cộng 11 càng lớn. Loại 11 là loại luôn 5 cặp.
- [ ] Số 1 không ghép được với ai cả :: 1 vẫn có thể ghép với số nhỏ hơn 11, ví dụ 1 + 9 = 10.
:::

:::hoi nhac-1 tay
Nhắc bài Hash table. Bài hai số có tổng k trên dãy **chưa xếp** thì dùng dict tốn bao nhiêu bộ nhớ thêm?
- [ ] O(1) :: Dict phải nhớ các số đã đi qua.
- [x] O(n) :: Trường hợp xấu nhất là nhớ gần hết dãy. Bài này sẽ làm với O(1) bộ nhớ, đổi lại dãy phải được xếp trước.
- [ ] O(n²) :: Mỗi số chỉ vào dict một lần.
:::

# 2. Hai người dò từ hai đầu
> Bạn và một người bạn tìm hai cuốn sách có tổng giá đúng 100 nghìn, sách đã xếp theo giá.

Bạn đứng ở cuốn rẻ nhất, bạn kia ở cuốn đắt nhất. Cộng lại:

- **Quá đắt:** người đứng ở phía đắt lùi vào một cuốn. Cuốn vừa bỏ chắc chắn vô dụng, vì đi với cuốn rẻ nhất mà còn quá.
- **Quá rẻ:** người đứng ở phía rẻ tiến lên một cuốn.
- **Vừa đúng:** xong.

Hai người chỉ tiến về phía nhau, nên tổng số bước không quá số sách.

# 3. Từ O(n²) xuống O(n)
> Thử mọi cặp trong 100 000 số là 5 tỷ cặp.

Mẹo ở đây không phải là "dùng hai biến". Vòng lặp lồng nhau cũng dùng hai biến. Mẹo là **mỗi lần so sánh, chứng minh được một phần tử không còn cơ hội**, nên bỏ nó vĩnh viễn.

Vì vậy trước khi dùng two pointers, hãy tự hỏi: *khi dời con trỏ này, vì sao tôi chắc mình không bỏ lỡ đáp án?* Không trả lời được thì cách đó sai.

Có hai dạng:

- **Ngược chiều:** hai đầu đi vào giữa. Dùng cho dãy đã xếp, chuỗi đối xứng.
- **Cùng chiều:** một con trỏ đọc, một con trỏ ghi hoặc một con đi nhanh gấp đôi. Bạn đã dùng ở bài Dồn số 0.

## Chứng minh bằng một ví dụ

Dãy đã xếp `[1, 3, 4, 6, 9]`, tìm hai số có tổng 10.

| trái | phải | Tổng | Kết luận |
|---|---|---|---|
| 1 | 9 | 10 | Đúng ngay |

Đổi thành tìm tổng 7:

| trái | phải | Tổng | Kết luận |
|---|---|---|---|
| 1 | 9 | 10 | Quá lớn. 9 đi với số **nhỏ nhất** còn quá, đi với số nào khác cũng quá. Bỏ 9 |
| 1 | 6 | 7 | Đúng |

Mỗi lần so sánh, ta bỏ vĩnh viễn một số. Có n số thì nhiều nhất n − 1 lần so. Nếu dãy **chưa xếp** thì câu "đi với số nào khác cũng quá" không còn đúng, và cả lập luận sụp đổ.

Khuôn chung của dạng ngược chiều, viết bằng lời:

1. Đặt trái ở đầu, phải ở cuối.
2. Khi trái còn nhỏ hơn phải: nhìn hai đầu, quyết định **bỏ bên nào** và nêu được lý do.
3. Hai con trỏ gặp nhau thì dừng.

# 4. Xem hai con trỏ đi vào nhau
> Dự đoán con trỏ nào sẽ đi trước khi bấm Tiến.

:::thuat
## Hai số có tổng k
goi: hai_so(ds, k)
nhap: ds = [1, 3, 4, 6, 9, 11] :: Dãy đã xếp tăng dần
nhap: k = 10 :: Tổng cần tìm
mau: Không có cặp nào | k=6
mau: Cặp nằm giữa | ds=[1, 2, 5, 6, 20, 30] | k=11
mau: Hai số | ds=[4, 6] | k=10
kiem: 2 <= len(ds) <= 14 and ds == sorted(ds) :: Cần 2 tới 14 số, xếp tăng dần.
ve: day ds | tro=trai,phai | sang=trai,phai | vung=trai,phai | ten=Dãy
bien: trai, phai, tong
do: ds, k = list(range(n)), -1 | 2,4,8,16,32,64
---
def hai_so(ds, k):
    trai, phai = 0, len(ds) - 1  #: Đứng ở hai đầu: {ds[trai]} và {ds[phai]}.
    while trai < phai:
        tong = ds[trai] + ds[phai]  #+ so sánh  #: {ds[trai]} + {ds[phai]} = {tong}, cần {k}.
        if tong == k:
            return [trai, phai]  #: Đúng {k}. Xong.
        if tong < k:  #?? Tổng {tong}, cần {k}. Dời con trỏ nào? | trai sang phải | phai sang trái
            trai += 1  #: Quá nhỏ. {ds[trai - 1]} đi với số lớn nhất còn lại mà vẫn thiếu, nên bỏ {ds[trai - 1]}.
        else:
            phai -= 1  #: Quá lớn. {ds[phai + 1]} đi với số nhỏ nhất còn lại mà vẫn thừa, nên bỏ {ds[phai + 1]}.
    return None  #: Hai con trỏ gặp nhau. Không có cặp nào.
## Hai cột chứa nhiều nước nhất
goi: nuoc(cot)
nhap: cot = [1, 8, 6, 2, 5, 4, 8, 3, 7] :: Chiều cao các cột
mau: Hai cột | cot=[4, 4]
mau: Thấp dần | cot=[9, 7, 5, 3, 1]
kiem: 2 <= len(cot) <= 14 and min(cot) >= 0 :: Cần 2 tới 14 số không âm.
ve: cot cot | tro=trai,phai | sang=trai,phai | xong=tot_o | ten=Các cột
bien: chua, tot
---
def nuoc(cot):
    trai, phai, tot, tot_o = 0, len(cot) - 1, 0, []  #: Bắt đầu với bể rộng nhất có thể.
    while trai < phai:
        chua = (phai - trai) * min(cot[trai], cot[phai])  #: Rộng {phai - trai}, cao bằng cột thấp hơn là {min(cot[trai], cot[phai])}, chứa {chua}.
        if chua > tot:
            tot, tot_o = chua, [trai, phai]  #: Nhiều nhất từ đầu tới giờ: {tot}.
        if cot[trai] < cot[phai]:  #?? Cột {cot[trai]} và cột {cot[phai]}. Bỏ cột nào? | Cột bên trái | Cột bên phải
            trai += 1  #: Bỏ cột trái. Giữ nó thì bể chỉ hẹp đi mà không cao hơn được.
        else:
            phai -= 1  #: Bỏ cột phải. Giữ nó thì bể chỉ hẹp đi mà không cao hơn được.
    return tot  #: Đáp án là {tot}.
:::

Ở bài cột nước, dãy **không** xếp thứ tự mà vẫn dùng được. Lý do: mực nước bị cột thấp hơn chặn. Giữ cột thấp và thu hẹp bể thì chỉ có thể tệ đi. Đó chính là câu trả lời cho câu hỏi "vì sao không bỏ lỡ đáp án".

# 5. Tự code: chuỗi đối xứng
> So hai đầu, đi vào giữa, bỏ qua dấu câu và khoảng trắng.

:::code doi-xung-bo-dau
:::

# 6. Trong AI: trộn hai danh sách kết quả tìm kiếm
> Hai con trỏ, mỗi con đứng ở đầu một danh sách đã xếp theo điểm.

:::chay tron_ket_qua.py
vector = [("doc7", 0.92), ("doc2", 0.81), ("doc5", 0.40)]  #: Kết quả tìm theo nghĩa, đã xếp điểm giảm dần.
tu_khoa = [("doc2", 0.88), ("doc9", 0.75), ("doc7", 0.10)]  #: Kết quả tìm theo từ khóa, cũng đã xếp.
def tron(a, b, k):
    """Trộn hai danh sách đã xếp giảm dần, bỏ trùng, lấy k tài liệu."""
    i = j = 0  #: Hai con trỏ, mỗi cái đứng ở đầu một danh sách.
    ra, da_co = [], set()  #: `da_co` nhớ tài liệu đã lấy, để không lấy hai lần.
    while len(ra) < k and (i < len(a) or j < len(b)):  #: Còn thiếu, và ít nhất một bên còn hàng.
        het_b = j == len(b)
        if het_b or (i < len(a) and a[i][1] >= b[j][1]):  #: Lấy bên `a` khi `b` đã hết, hoặc khi đầu bên `a` cao điểm hơn. Hỏi `het_b` trước để `b[j]` không bị tràn.
            ten, diem = a[i]
            i += 1  #: Lấy xong thì con trỏ bên đó tiến lên.
        else:
            ten, diem = b[j]
            j += 1
        if ten not in da_co:  #: `doc7` và `doc2` có ở cả hai bên, chỉ giữ lần đầu.
            da_co.add(ten)
            ra.append((ten, diem))
    return ra
for ten, diem in tron(vector, tu_khoa, 3):
    print(ten, diem)
:::

RAG hay tìm bằng hai cách rồi trộn lại. Phase 10 sẽ cho thấy vì sao so thẳng hai loại điểm như trên là chưa công bằng, và cách sửa.

# 7. Lỗi hay gặp
> Dấu bằng và dãy chưa xếp.

:::hoi loi-1
Hàm này tìm hai số khác vị trí có tổng k. In ra gì?
```
def hai_so(ds, k):
    t, p = 0, len(ds) - 1
    while t <= p:
        s = ds[t] + ds[p]
        if s == k:
            return [t, p]
        if s < k:
            t += 1
        else:
            p -= 1

print(hai_so([1, 5, 9], 10))
```
- [x] [0, 2] :: 1 + 9 đúng bằng 10 nên trả về ngay. Nhưng thử `k = 2` thì nó trả về `[0, 0]`: dùng số 1 hai lần. Dấu `<=` là lỗi, chỉ là dữ liệu này chưa làm nó lộ ra.
- [ ] [1, 1] :: Nó gặp cặp (1, 9) trước.
- [ ] None :: Có cặp 1 và 9.
:::

:::hoi loi-2 tay
Chạy two pointers ngược chiều để tìm tổng k trên dãy **chưa xếp** thì sao?
- [ ] Báo lỗi :: Không có gì để báo lỗi. Đó mới là chỗ nguy hiểm.
- [ ] Vẫn đúng, chỉ chậm hơn vì phải đi lại nhiều lượt :: Nó vẫn O(n), nhưng lý do để bỏ một số không còn đúng.
- [x] Có thể bỏ lỡ đáp án mà không báo gì :: Lập luận "đi với số lớn nhất còn lại mà vẫn thiếu" chỉ đúng khi dãy đã xếp.
:::

# 8. Bài tập
> Với mỗi bài, viết ra trước: khi dời con trỏ này, vì sao chắc chắn không bỏ lỡ.

:::baitap bo-trung-tai-cho binh-phuong-xep ba-so-tong-khong
:::

# 9. Kiểm tra
> Trọng tâm là lập luận, không phải code.

:::giaithich giai-thich
Trên dãy tăng dần, khi `ds[trai] + ds[phai] < k`, vì sao được phép bỏ hẳn `ds[trai]`?
- `ds[phai]` là số lớn nhất trong những số còn lại.
- `ds[trai]` cộng với số lớn nhất mà vẫn nhỏ hơn k, thì cộng với bất kỳ số nào khác cũng nhỏ hơn k.
- Vậy mọi cặp chứa `ds[trai]` đều sai, bỏ nó không mất đáp án.
:::

:::hoi kt-1 tay
Vì sao two pointers ngược chiều là O(n) dù có thể có vòng `while` lồng bên trong để bỏ qua ký tự?
- [x] Mỗi bước có ít nhất một con trỏ tiến vào, và chúng không bao giờ quay lại :: Tổng số bước của cả hai không quá n, bất kể viết bằng mấy vòng while.
- [ ] Vì vòng `while` bên trong chỉ chạy đúng một lần cho mỗi lượt của vòng bên ngoài :: Nó có thể chạy nhiều lần, nhưng mỗi lần đều tiêu bớt một phần tử.
- [ ] Vì dãy đã được xếp :: Đã xếp giúp lập luận đúng, không phải lý do của O(n).
:::
