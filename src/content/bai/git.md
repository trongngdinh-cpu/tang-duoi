---
title: Git từ bên trong
phase: 1
order: 22
summary: Commit là một ảnh chụp trỏ về ảnh trước đó. Branch chỉ là một cái nhãn. Tự viết một Git bé xíu.
pattern: đồ thị, địa chỉ theo nội dung
needs: [class-object]
mainTask: bam-blob
videos:
  - id: "HVsySz-h9r4"
    title: "Git Tutorial for Beginners: Command-Line Fundamentals"
    range: "Xem cả video, vừa xem vừa gõ theo trên máy"
    why: "Tập các lệnh thật trong terminal."
    ask: "git add và git commit khác nhau ở đâu?"
sources:
  - title: Pro Git, mục Git Objects
    url: https://git-scm.com/book/en/v2/Git-Internals-Git-Objects
    note: Cách tính SHA-1 của một file, tree và commit chứa gì
    checked: "2026-12-22"
---

# 1. Xóa branch thì mất gì
> Phần lớn nỗi sợ Git đến từ câu hỏi này.

:::hoi doan-1 tay
Bạn tạo branch `thu`, làm 3 commit, gộp (merge) vào `main`, rồi xóa branch `thu`. Ba commit đó đâu rồi?
- [ ] Mất hết :: Branch chỉ là một cái nhãn chỉ vào một commit. Gỡ nhãn không xóa món đồ.
- [x] Vẫn còn, đi từ `main` ngược về là thấy :: Sau khi merge, `main` nối tới các commit đó. Nhãn `thu` không cần nữa.
- [ ] Chỉ còn commit cuối cùng :: Mỗi commit trỏ về commit trước nó, nên giữ được cả chuỗi.
:::

:::hoi nhac-1
Nhắc bài HTTP. In ra gì?
```
import json
r = '{"next": null, "items": [1]}'
d = json.loads(r)
print(d["next"] is None)
```
- [x] True :: `null` của JSON thành `None` của Python.
- [ ] False :: `null` không phải là chữ "null", vì nó không có nháy.
- [ ] Báo lỗi :: `null` là giá trị hợp lệ trong JSON.
:::

# 2. Cuốn album ảnh
> Mỗi commit là một tấm ảnh chụp cả project, sau lưng ghi "tấm trước là tấm nào".

Bạn chụp ảnh căn phòng mỗi khi dọn xong một góc. Sau lưng mỗi tấm ghi ngày, ghi đã làm gì, và ghi **số của tấm trước đó**. Muốn xem phòng hôm thứ Ba thế nào thì lật lại đúng tấm đó.

- **Commit**: một tấm ảnh, có mã riêng.
- **Branch**: tờ giấy nhớ dán vào một tấm ảnh, ghi "đang ở đây". Chụp thêm thì giấy nhớ dời sang tấm mới.
- **HEAD**: bạn đang cầm tờ giấy nhớ nào.
- **Merge**: tấm ảnh có **hai** tấm trước.

Nghe quen không? Vẫn là nhãn dán và object của bài 2.

# 3. Vì sao cần, và hai chỗ dễ nhầm
> Ba khu vực: bàn làm việc, giỏ chờ, album.

| Khu vực | Lệnh đưa vào |
|---|---|
| Thư mục bạn đang sửa | sửa file bình thường |
| Giỏ chờ (staging) | `git add ten_file.py` |
| Album (repo trong máy) | `git commit -m "Thêm phần đọc file"` |
| GitHub | `git push` |

Giỏ chờ cho bạn chọn: sửa 5 file nhưng chỉ chụp 2 file liên quan tới nhau vào một commit.

**Git** là chương trình chạy trên máy bạn. **GitHub** là trang web giữ một bản sao. Mất mạng vẫn commit được, chỉ không push được.

Quy trình khi làm nhóm:

```
git switch -c them-dang-nhap
git add .
git commit -m "Thêm form đăng nhập"
git push -u origin them-dang-nhap
```

Rồi mở Pull Request trên GitHub để người khác đọc trước khi gộp vào `main`.

# 4. Commit, branch, merge là các mũi tên
> Mô phỏng bằng class. Để ý nhãn dời đi, còn commit thì đứng yên.

:::lab
## Branch
class Commit:
    def __init__(self, tin, truoc=None):
        self.tin = tin
        self.truoc = truoc

main = Commit("A")
main = Commit("B", main)
thu = main
thu = Commit("C", thu)
print(main.tin, thu.tin)
? 10 | C C | A C
## Đi ngược lịch sử
class Commit:
    def __init__(self, tin, truoc=None):
        self.tin = tin
        self.truoc = truoc

head = Commit("C", Commit("B", Commit("A")))
c = head
while c:
    print(c.tin)
    c = c.truoc
? 9 | A | None
:::

Tạo branch gần như không tốn gì, vì chỉ là thêm một nhãn. Đừng ngại tạo branch mới cho mỗi việc.

**Merge** tạo commit có hai cha. Nếu hai bên cùng sửa một dòng thì Git không đoán được, nó dừng lại và đánh dấu trong file để bạn chọn. Đó là conflict: không phải lỗi, chỉ là câu hỏi.

# 5. Tự code: tính mã của một file
> Mã đó không phải ngẫu nhiên. Nó được tính từ chính nội dung.

:::code bam-blob
:::

# 6. Trong AI: quản lý phiên bản của thí nghiệm
> Biết chắc kết quả này sinh ra từ code nào, dữ liệu nào.

:::chay dau_van_tay_du_lieu.py
import hashlib
import json

def ma(noi_dung):
    return hashlib.sha1(noi_dung.encode()).hexdigest()[:7]

du_lieu = "mèo,0\nchó,1\n"
cau_hinh = {"lr": 0.01, "epoch": 5}

lan_1 = {"data": ma(du_lieu), "cfg": ma(json.dumps(cau_hinh, sort_keys=True)), "acc": 0.91}
cau_hinh["lr"] = 0.02
lan_2 = {"data": ma(du_lieu), "cfg": ma(json.dumps(cau_hinh, sort_keys=True)), "acc": 0.87}

print(lan_1)
print(lan_2)
print("cùng dữ liệu:", lan_1["data"] == lan_2["data"])
print("cùng cấu hình:", lan_1["cfg"] == lan_2["cfg"])
:::

Đổi một ký tự là mã đổi hoàn toàn. File dữ liệu nặng và file trọng số của model thì **đừng** đưa vào Git, chỉ ghi lại mã của chúng.

# 7. Lỗi hay gặp
> Có một lỗi không sửa được bằng cách commit thêm.

:::hoi loi-1 tay
Bạn lỡ commit file `.env` chứa key, rồi xóa file và commit lần nữa. Key đã an toàn chưa?
- [ ] Rồi, file đã bị xóa :: Chỉ xóa ở ảnh mới. Ảnh cũ trong album vẫn có.
- [x] Chưa, nó vẫn nằm trong commit cũ :: Hủy key đó và tạo key mới. Ghi `.env` vào `.gitignore` **trước** commit đầu tiên.
- [ ] Rồi, miễn là repo có ít người xem :: Key trên repo public bị bot tìm ra rất nhanh.
:::

:::hoi loi-2 tay
Commit nào giúp ích nhất cho bạn sáu tháng sau?
- [ ] "update" :: Không nói gì cả. Tìm lại phải mở từng commit.
- [ ] "Sửa 12 file" :: Git đã tự biết có bao nhiêu file.
- [x] "Chặn điểm âm khi nhập điểm" :: Nói rõ đã đổi gì về mặt ý nghĩa. Mỗi commit một việc thì viết được câu như vậy.
:::

:::hoi loi-3 tay
Bạn sửa file rồi chạy `git commit -m "..."` mà không `git add`. Thay đổi có vào commit không?
- [ ] Có, commit lấy mọi thứ đang có :: Commit chỉ lấy thứ trong giỏ chờ.
- [x] Không, vì chưa nằm trong giỏ chờ :: Chạy `git status` để xem gì đang ở đâu. Tập thói quen gõ nó trước mỗi lần commit.
- [ ] Có, nhưng bị đánh dấu là nháp :: Git không có khái niệm nháp.
:::

# 8. Bài tập
> Ba lệnh thật: git log, git status và git merge-base.

:::baitap lich-su khac-nhau to-tien-chung
:::

# 9. Kiểm tra
> Vẽ các commit ra giấy bằng vòng tròn và mũi tên.

:::giaithich giai-thich
Vì sao tạo một branch mới trong Git gần như không tốn gì?
- Branch chỉ là một cái nhãn, ghi mã của một commit.
- Không file nào bị chép khi tạo branch.
- Commit mới trỏ về commit cũ nên phần chung vẫn dùng chung.
- Xóa branch là gỡ nhãn, các commit không bị xóa ngay.
:::

:::hoi kt-1 tay
Hai file khác tên nhưng nội dung giống hệt nhau. Git cất mấy bản nội dung?
- [ ] 2 :: Mã được tính từ nội dung, không từ tên file.
- [x] 1 :: Cùng nội dung thì cùng mã, nên chỉ cất một lần. Tên file nằm ở chỗ khác, gọi là tree.
- [ ] Tùy kích thước file :: Cách tính mã không phụ thuộc vào việc file to hay nhỏ.
:::
