---
title: Hệ điều hành và tiến trình
phase: 2
order: 5
summary: Một chương trình đang chạy là gì, vì sao máy một nhân vẫn mở được chục cửa sổ, và fork, thread khác nhau ra sao.
pattern: chia lượt, tách riêng bộ nhớ
needs: [bo-nho]
mainTask: round-robin
lab:
  id: tien-trinh
  title: Chia lượt CPU
  text: Ba tiến trình giành một CPU, đổi độ dài mỗi lượt và xem ai phải chờ.
books:
  - "Operating Systems: Three Easy Pieces | Remzi và Andrea Arpaci-Dusseau | Chương 4 tới 7, Processes và Scheduling | Mỗi chương vài trang, bắt đầu bằng một câu hỏi. Miễn phí. | https://pages.cs.wisc.edu/~remzi/OSTEP/"
videos:
  - "26QPDBe-NB8 | Operating Systems: Crash Course Computer Science #18 | CrashCourse | Cả video | Kể hệ điều hành ra đời để giải quyết chuyện gì. | Vì sao một chương trình không được đọc bộ nhớ của chương trình khác?"
sources:
  - "Python multiprocessing | https://docs.python.org/3/library/multiprocessing.html | Tạo tiến trình riêng, mỗi tiến trình có bộ nhớ và GIL riêng"
  - "Operating Systems: Three Easy Pieces | https://pages.cs.wisc.edu/~remzi/OSTEP/ | Định nghĩa tiến trình, chuyển ngữ cảnh, và round robin"
---

# 1. Mười cửa sổ, một CPU
> Máy có một nhân. Bạn vừa nghe nhạc, vừa gõ chữ, vừa tải file.

:::hoi doan-1 tay
Một nhân làm nhiều việc cùng lúc bằng cách nào?
- [ ] Nó thật sự làm mọi việc cùng lúc, mỗi việc dùng một phần nhỏ của nhân đó, nên việc nào cũng chậm đi một chút :: Một nhân tại một thời điểm chỉ chạy một chương trình.
- [x] Mỗi việc được chạy vài mili giây rồi nhường việc khác, đổi nhanh tới mức bạn tưởng là cùng lúc :: Như phim chỉ là 24 tấm ảnh mỗi giây.
- [ ] Nó gộp các chương trình thành một :: Mỗi chương trình vẫn riêng biệt.
:::

:::hoi nhac-1 tay
Nhắc bài Queue. Người mới tới đứng ở đâu, ai được phục vụ trước?
- [ ] Đứng đầu, phục vụ người mới :: Đó là stack.
- [x] Đứng cuối, phục vụ người ở đầu :: Hệ điều hành xếp các tiến trình đúng như vậy, chỉ khác là phục vụ chưa xong thì quay lại đứng cuối hàng.
- [ ] Đứng đâu cũng được :: Khi đó có người chờ mãi.
:::

# 2. Công thức và món đang nấu
> File `app.py` là công thức. Tiến trình là món đang nấu trên bếp.

Một công thức có thể nấu cùng lúc ở ba bếp. Mỗi bếp có nguyên liệu riêng, đang ở bước riêng.

**Tiến trình** (process) là một chương trình đang chạy, gồm: vùng bộ nhớ riêng, vị trí đang chạy, và các file đang mở. Hai tiến trình **không** đọc được biến của nhau. Trình duyệt treo một tab mà các tab khác vẫn sống là nhờ mỗi tab là một tiến trình.

**Luồng** (thread) là một dòng chạy bên trong tiến trình. Các luồng của cùng một tiến trình **dùng chung** bộ nhớ: như nhiều người cùng nấu trong một bếp.

| | Tiến trình | Luồng |
|---|---|---|
| Bộ nhớ | Riêng | Chung |
| Tạo ra | Đắt | Rẻ |
| Trao đổi dữ liệu | Phải gửi qua lại | Đọc thẳng biến chung |
| Một cái chết | Không ảnh hưởng cái khác | Có thể kéo sập cả tiến trình |

# 3. Việc của hệ điều hành
> Đứng giữa chương trình và phần cứng.

- **Chia lượt CPU:** ai chạy, chạy bao lâu.
- **Chia bộ nhớ:** mỗi tiến trình tưởng mình có cả bộ nhớ, thật ra địa chỉ đã được dịch sang chỗ khác. Đọc lung tung thì bị dừng ngay, C++ gọi là *segmentation fault*.
- **Quản file và thiết bị:** chương trình không tự chạm vào ổ đĩa, nó nhờ hệ điều hành qua *system call*.

Mỗi lần đổi từ tiến trình này sang tiến trình khác phải cất và nạp lại trạng thái, gọi là **chuyển ngữ cảnh**. Tốn vài micro giây, cộng thêm việc cache phải nạp lại. Đổi quá thường xuyên thì máy bận đổi hơn là làm.

:::hoi vi-sao tay
Mỗi lượt ngắn quá hoặc dài quá thì sao?
- [ ] Ngắn luôn tốt hơn, vì ai cũng được chạy và công bằng hơn :: Mỗi lần đổi đều tốn phí.
- [x] Ngắn quá thì tốn công đổi, dài quá thì bấm phím phải chờ :: Linux thường cho mỗi lượt vài mili giây, tùy số tiến trình đang chờ.
- [ ] Không khác gì :: Tổng việc như nhau nhưng thời gian chờ khác hẳn.
:::

## Một tiến trình ở một trong ba trạng thái

- **Đang chạy** (*running*): đang giữ một nhân CPU.
- **Sẵn sàng** (*ready*): chạy được, nhưng chưa tới lượt.
- **Đang chờ** (*blocked*): chờ ổ đĩa, mạng, bàn phím. Không tốn CPU.

Máy bạn đang có vài trăm tiến trình nhưng CPU vẫn rảnh, vì gần hết ở trạng thái thứ ba.

## Bộ nhớ của một tiến trình

| Vùng | Chứa gì |
|---|---|
| Code | Các lệnh máy |
| **Stack** | Khung của các hàm đang gọi. Nhỏ, tự dọn khi hàm xong |
| **Heap** | Object tạo ra lúc chạy. Trong Python, mọi list, dict đều ở đây |

Đệ quy quá sâu là tràn stack. Tạo list quá lớn là hết heap.

:::chay hoi_he_dieu_hanh.py
import os, sys, time
print("mã tiến trình:", os.getpid())  #: Mỗi tiến trình có một mã số, gọi là PID. Task Manager hiện đúng số này.
t, cpu = time.perf_counter(), time.process_time()  #: Hai đồng hồ khác nhau: giờ thật trên tường, và thời gian CPU **thật sự làm việc** cho mình.
time.sleep(0.2)  #: Xin hệ điều hành cho ngủ. Tiến trình chuyển sang trạng thái chờ.
print(f"giờ thật {time.perf_counter() - t:.1f}s, CPU dùng {time.process_time() - cpu:.1f}s")  #: Trôi qua 0.2 giây nhưng gần như không tốn CPU. Thấy hai số này lệch nhiều nghĩa là chương trình đang chờ chứ không phải đang tính.
:::

# 4. Chia lượt
> Thử đổi độ dài mỗi lượt từ 1 lên 10.

:::thuat khoa=round-robin
## Round robin
goi: chay(viec, luot)
nhap: viec = {"nhạc": 3, "gõ chữ": 2, "tải file": 7} :: Tên tiến trình và thời gian cần
nhap: luot = 2 :: Độ dài mỗi lượt
mau: Lượt rất dài | luot=10
mau: Lượt rất ngắn | luot=1
kiem: 1 <= len(viec) <= 5 and 1 <= luot <= 20 and all(1 <= t <= 12 for t in viec.values()) :: Tối đa 5 tiến trình, mỗi cái cần 1 tới 12, mỗi lượt từ 1 tới 20.
ve: hang [f"{t}: còn {c}" for t, c in q] | ten=Hàng đợi
ve: dai nhat_ky | sang=[len(nhat_ky) - 1] | ten=CPU đã làm gì, theo thời gian
ve: tu xong | ten=Lúc hoàn thành
bien: gio
---
from collections import deque

def chay(viec, luot):
    q, gio, nhat_ky, xong = deque(viec.items()), 0, [], {}  #= Mọi tiến trình đứng vào hàng  #: {len(viec)} tiến trình đứng vào hàng.
    while q:
        ten, con = q.popleft()  #= Lấy tiến trình ở đầu hàng
        t = min(luot, con)  #= Cho nó chạy một lượt, hoặc ít hơn nếu sắp xong
        nhat_ky.append([gio, gio + t, ten])
        gio += t  #+ chuyển ngữ cảnh  #: {ten} chạy {t}, giờ là {gio}.
        if con > t:  #= Chưa xong thì về cuối hàng  #?? {ten} còn cần {con - t}. Giờ sao? | Về cuối hàng | Xong, rời hàng  #: Còn cần {con - t}. || Chưa xong, về cuối hàng. || Xong.
            q.append((ten, con - t))
        else:
            xong[ten] = gio  #= Xong thì ghi lại giờ hoàn thành  #: {ten} xong lúc {gio}.
    return xong
:::

Với lượt bằng 10, "gõ chữ" phải chờ nhạc xong hẳn. Với lượt bằng 1, nó được phục vụ sớm nhưng số lần chuyển ngữ cảnh tăng lên.

# 5. Tự code: bộ chia lượt
> Tính luôn cả chi phí mỗi lần đổi.

:::code round-robin
:::

# 6. Trong AI: vì sao DataLoader có `num_workers`
> PyTorch mở thêm tiến trình chỉ để đọc dữ liệu.

:::chay dataloader.py
def tong_giay(so_batch, doc, tinh, workers):  #: `doc` là số giây đọc một batch, `tinh` là số giây GPU xử lý một batch.
    """workers = 0: đọc xong mới tính. workers > 0: đọc trước trong lúc GPU tính."""
    if workers == 0:  #: Một người làm cả hai việc, nên cộng lại.
        return so_batch * (doc + tinh)
    return doc + so_batch * max(tinh, doc / workers)  #: Nhiều người đọc sẵn trong lúc GPU tính. Tốc độ bằng bên **chậm hơn**: GPU, hoặc cả đội đọc cộng lại. Phần `doc` ở đầu là chờ batch đầu tiên.

for w in (0, 1, 2, 4, 8):  #: Từ 4 lên 8 không nhanh thêm: đọc đã nhanh hơn GPU rồi.
    print(f"num_workers = {w}: {tong_giay(1000, 0.4, 0.1, w):6.1f} giây")
:::

Dùng tiến trình chứ không dùng luồng vì trong CPython, các luồng phải thay nhau giữ một khóa chung tên là GIL, nên không cùng tính toán được. Bài sau nói về nó. Từ 4 lên 8 không nhanh thêm vì nút thắt đã chuyển sang GPU.

# 7. Lỗi hay gặp
> Bộ nhớ riêng nghĩa là riêng thật.

:::hoi loi-1 tay
Chương trình tạo một tiến trình con bằng `multiprocessing`, tiến trình con tăng biến toàn cục `dem` lên 1. Ở tiến trình cha, `dem` bằng bao nhiêu?
- [ ] Tăng thêm 1 :: Tiến trình con làm việc trên bản sao của riêng nó.
- [x] Vẫn như cũ :: Hai tiến trình không dùng chung biến. Muốn gửi kết quả về thì dùng `Queue`, `Pool.map`, hoặc giá trị trả về.
- [ ] Báo lỗi :: Không lỗi gì, chỉ là không thấy thay đổi. Vì vậy mới khó tìm.
:::

:::hoi loi-2 tay
Mở 64 tiến trình trên máy 8 nhân để tính cho nhanh. Kết quả?
- [ ] Nhanh gấp khoảng 64 lần, vì mỗi tiến trình có bộ nhớ riêng nên không phải chờ nhau :: Chỉ có 8 nhân làm việc thật.
- [x] Không nhanh hơn 8 tiến trình, có khi còn chậm hơn vì chuyển ngữ cảnh và tốn RAM :: Việc nặng tính toán thì số tiến trình nên bằng số nhân. Việc chủ yếu ngồi chờ mạng thì dùng asyncio.
- [ ] Máy sẽ từ chối :: Hệ điều hành vẫn cho, chỉ là phải chia lượt.
:::

# 8. Bài tập
> Bài khó là cách chia lượt gần với hệ điều hành thật.

:::baitap dich-dia-chi viec-ngan-truoc uu-tien-nhieu-tang
:::

# 9. Kiểm tra
> Dùng hình ảnh nhà bếp.

:::giaithich giai-thich
Tiến trình và luồng khác nhau thế nào, và khi nào chọn cái nào?
- Tiến trình có bộ nhớ riêng, luồng trong cùng tiến trình dùng chung bộ nhớ.
- Tiến trình an toàn hơn vì cái này hỏng không kéo theo cái kia, nhưng tạo ra đắt hơn và phải gửi dữ liệu qua lại.
- Luồng nhẹ và chia sẻ dữ liệu dễ, nhưng dễ giẫm chân nhau khi cùng sửa một biến.
- Trong Python, việc nặng tính toán nên dùng nhiều tiến trình, việc chờ mạng thì luồng hoặc asyncio.
:::

:::hoi kt-1 tay
Chuyển ngữ cảnh là gì?
- [ ] Đổi từ cửa sổ này sang cửa sổ khác trên màn hình, chương trình ở cửa sổ cũ thì tạm dừng :: Đó là việc của giao diện.
- [x] Cất trạng thái của tiến trình đang chạy và nạp trạng thái của tiến trình khác :: Phần này không làm được việc gì có ích cho chương trình, nên càng ít càng tốt.
- [ ] Chép chương trình từ ổ đĩa vào RAM :: Đó là lúc khởi động chương trình.
:::
