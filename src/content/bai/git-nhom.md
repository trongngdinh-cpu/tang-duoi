---
title: Làm việc nhóm với Git
phase: 2
order: 14
summary: Branch, pull request, review, xung đột. Cách nhiều người sửa cùng một project mà không giẫm chân nhau.
pattern: thay đổi nhỏ, gộp ba bên
needs: [git, debug-test]
mainTask: gop-ba-ben
lab:
  id: gop-ba-ben
  title: Gộp ba bên
  text: So bản gốc với hai bản sửa, xem dòng nào Git tự gộp và dòng nào xung đột.
videos:
  - "FdZecVxzJbk | Git Tutorial: Fixing Common Mistakes and Undoing Bad Commits | Corey Schafer | Cả video, vừa xem vừa gõ theo | Lỡ commit nhầm branch, nhầm file, nhầm lời nhắn: mỗi lỗi một cách gỡ. | Khi nào dùng git revert thay vì git reset?"
sources:
  - "Pro Git, Basic Merging | https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging | Gộp ba bên và cách xử lý xung đột"
  - "GitHub flow | https://docs.github.com/en/get-started/using-github/github-flow | Quy trình branch, pull request, review, merge"
---

# 1. Hai người cùng sửa một file
> An sửa dòng 3. Chi sửa dòng 10. Cả hai cùng đẩy lên.

:::hoi doan-1 tay
Git có gộp được hai bản đó mà không hỏi ai không?
- [x] Được, vì hai chỗ sửa không đụng nhau :: Nó so cả hai với bản gốc chung, thấy mỗi người sửa một chỗ nên lấy cả hai.
- [ ] Không, cùng một file là xung đột :: Xung đột tính theo đoạn dòng, không theo file.
- [ ] Được, nó lấy bản của người đẩy sau :: Vậy thì mất công của An.
:::

:::hoi nhac-1 tay
Nhắc bài Git. Một branch thật ra là gì?
- [ ] Một bản sao của cả project :: Vậy thì tốn chỗ và chậm.
- [x] Một cái nhãn trỏ tới một commit :: Vì vậy tạo branch gần như miễn phí, cứ mỗi việc một branch.
- [ ] Một thư mục riêng :: Các file trong thư mục đổi theo khi bạn chuyển branch.
:::

# 2. Sửa sách giáo khoa cùng nhau
> Không ai viết thẳng vào bản đang in.

Mỗi người chụp một bản, sửa trên bản của mình, rồi gửi cho nhóm: "tôi đề nghị sửa ba chỗ này, vì lý do này". Người khác đọc, góp ý, đồng ý, rồi mới đưa vào bản chính.

Đó là **pull request**: một đề nghị thay đổi, kèm lời giải thích, để người khác đọc trước khi vào `main`.

# 3. Quy trình hằng ngày
> Năm bước, lặp đi lặp lại.

## Local, remote, và chữ origin

- **Local**: repo trên máy bạn, có đầy đủ lịch sử.
- **Remote**: một bản khác ở nơi khác, thường là GitHub. `origin` chỉ là **tên gọi tắt** của địa chỉ đó.
- `git fetch`: tải các commit mới về, chưa đụng tới file của bạn.
- `git pull`: `fetch` rồi gộp luôn vào branch đang đứng.
- `git push`: đưa commit của bạn lên. Bị từ chối nếu trên đó có commit bạn chưa có, để bạn không đè mất việc của người khác.

`main` trên máy bạn và `origin/main` là **hai** cái nhãn khác nhau. Chữ "your branch is behind origin/main by 3 commits" nghĩa là nhãn của bạn đang đứng sau 3 commit.

**Lời nhắn commit tốt** hoàn thành câu: "Commit này sẽ...". Viết `Chặn đăng nhập khi mật khẩu rỗng`, đừng viết `fix bug`, `update`, `asdf`. Sáu tháng sau, người đọc lại chính là bạn.


```
git switch -c sua-loi-dang-nhap      # 1. branch mới từ main mới nhất
git commit -m "Chặn mật khẩu rỗng"   # 2. commit nhỏ, mỗi cái một ý
git push -u origin HEAD              # 3. đẩy lên
                                     # 4. mở pull request, máy chạy test, người đọc code
                                     # 5. gộp vào main, xóa branch
```

Vài thói quen của nhóm tốt:

- **PR nhỏ.** 200 dòng thì được đọc kỹ. 2 000 dòng thì được bấm "Đồng ý" cho xong.
- **Branch sống ngắn**, một hai ngày. Để hai tuần thì `main` đã đi rất xa.
- **CI chạy test tự động** trên mỗi PR. Đỏ thì không gộp.
- **Review là đọc code, không phải chấm người.** Hỏi "chỗ này nếu list rỗng thì sao?" thay vì "sao viết ẩu vậy?".

**Merge hay rebase?** Merge tạo một commit có hai cha, giữ nguyên lịch sử. Rebase chép các commit của bạn đặt lên đầu `main` mới nhất, lịch sử thẳng băng nhưng **mã commit đổi hết**. Vì vậy đừng rebase branch mà người khác cũng đang dùng.

:::hoi vi-sao tay
Vì sao PR 2 000 dòng hay lọt lỗi hơn PR 200 dòng, tính theo từng dòng?
- [ ] Vì viết nhiều thì mệt :: Có thể, nhưng còn lý do lớn hơn.
- [x] Vì không ai đọc nổi kỹ 2 000 dòng :: Người review mất tập trung sau vài trăm dòng. Chia nhỏ là cách rẻ nhất để có review thật.
- [ ] Vì Git gộp sai file lớn :: Git không quan tâm số dòng.
:::

# 4. Gộp ba bên
> Bản gốc chung là chìa khóa. Thiếu nó thì không biết ai đã sửa.

Chỉ nhìn bản A có `x = 1` và bản B có `x = 2` thì không biết lấy cái nào. Biết bản gốc là `x = 1` thì rõ ngay: A không sửa, B đã sửa, lấy B.

:::thuat khoa=gop-ba-ben
## Gộp từng dòng
goi: gop(goc, a, b)
nhap: goc = ["x = 1", "y = 2", "z = 3", "in(x)"] :: Bản gốc chung
nhap: a = ["x = 10", "y = 2", "z = 3", "in(x, y)"] :: Bản của An
nhap: b = ["x = 1", "y = 5", "z = 3", "in(z)"] :: Bản của Chi
mau: Sửa giống nhau | a=["x = 9", "y = 2", "z = 3", "in(x)"] | b=["x = 9", "y = 2", "z = 3", "in(x)"]
mau: Chỉ một người sửa | a=["x = 1", "y = 2", "z = 3", "in(x)"]
kiem: 1 <= len(goc) == len(a) == len(b) <= 7 :: Ba bản phải cùng số dòng, tối đa 7 dòng.
ve: bang [[goc[k], a[k], b[k]] for k in range(len(goc))] | cot=["gốc", "An", "Chi"] | o=(i, cot) if i >= 0 else None | hang=range(1, len(goc) + 1) | ten=Ba bản cạnh nhau
ve: chu "\n".join(ra) | ten=Bản đã gộp
bien: xung_dot
---
def gop(goc, a, b):
    ra, xung_dot, i, cot = [], 0, -1, 0
    for i in range(len(goc)):  #= Xét từng dòng, so với bản gốc
        if a[i] == b[i]:  #= Hai bên giống nhau thì lấy
            cot = 1
            ra.append(a[i])  #: Dòng {i + 1}: hai bên giống nhau, lấy luôn.
        elif a[i] == goc[i]:  #= An không sửa thì lấy của Chi
            cot = 2
            ra.append(b[i])  #: Dòng {i + 1}: An để nguyên, Chi đã sửa. Lấy của Chi.
        elif b[i] == goc[i]:  #= Chi không sửa thì lấy của An
            cot = 1
            ra.append(a[i])  #: Dòng {i + 1}: Chi để nguyên, An đã sửa. Lấy của An.
        else:
            cot, xung_dot = 0, xung_dot + 1
            ra += ["<<<<<<< An", a[i], "=======", b[i], ">>>>>>> Chi"]  #= Cả hai cùng sửa, khác nhau: để người quyết  #: Dòng {i + 1}: cả hai cùng sửa và khác nhau. Git không đoán, đánh dấu để người chọn.
    return ra  #: Xong, có {xung_dot} chỗ xung đột.
:::

Git thật còn phải khớp các dòng khi có dòng thêm, dòng xóa. Nó dùng đúng bài dãy con chung dài nhất bạn sẽ học ở Phase 3.

## Khi gặp xung đột

Mở file, tìm `<<<<<<<`. Đọc **cả hai** bên, hiểu mỗi người muốn gì, viết lại đoạn đó cho đúng ý cả hai. Xóa ba dòng đánh dấu, chạy test, rồi commit. Đừng bấm "Lấy của tôi" cho nhanh.

# 5. Tự code: gộp ba bên
> Lần này là các dict cấu hình, có key được thêm và bị xóa.

:::code gop-ba-ben
:::

# 6. Trong AI: review code do AI viết
> Bạn là người bấm nút gộp, nên lỗi là của bạn.

:::chay kiem_pr.py
import re
pr = {  #: Thông tin của một pull request, gom vào dict.
    "them": 640,
    "xoa": 12,
    "file": ["src/dang_nhap.py", "src/thanh_toan.py", ".env"],
    "noi_dung": 'KEY = "sk-abc123def456ghi789"\ndef test_dang_nhap():\n    assert True\n',
    "mo_ta": "",
}
def soat(pr):  #: Dùng `yield` để đưa ra từng lỗi, có bao nhiêu báo bấy nhiêu.
    if pr["them"] + pr["xoa"] > 400:  #: Quá dài thì không ai đọc kỹ.
        yield "Quá 400 dòng, nên tách nhỏ"
    if any(f.endswith(".env") for f in pr["file"]):  #: File `.env` chứa mật khẩu. Đã đẩy lên thì phải **đổi mật khẩu**, xóa file sau đó không cứu được vì lịch sử vẫn còn.
        yield "Có file .env, không bao giờ đưa lên Git"
    if re.search(r"sk-[A-Za-z0-9]{12,}", pr["noi_dung"]):  #: Biểu thức chính quy: chữ `sk-` theo sau là ít nhất 12 chữ hoặc số. Đó là dáng của nhiều loại API key.
        yield "Có thứ trông như API key"
    if "assert True" in pr["noi_dung"]:  #: Test luôn đúng, viết cho có.
        yield "Có test không kiểm tra gì"
    if not pr["mo_ta"].strip():
        yield "Chưa giải thích vì sao sửa"
for loi in soat(pr):
    print("-", loi)
:::

AI viết code nhanh và rất tự tin. Hãy đọc như đọc code của một người lạ giỏi nhưng chưa biết gì về dự án: có xử lý trường hợp rỗng không, test có thật sự kiểm tra gì không, có sửa thứ không ai nhờ không.

# 7. Lỗi hay gặp
> Một lỗi mất code của người khác, một lỗi mất tiền.

:::hoi loi-1 tay
`git push` bị từ chối vì bản trên server mới hơn. Có người mách `git push --force`. Chuyện gì xảy ra?
- [ ] Hai bản được gộp lại, chỗ nào đụng nhau thì Git hỏi bạn từng dòng :: `--force` không gộp gì.
- [x] Bản của bạn đè lên, commit của người khác biến mất khỏi branch :: Đúng ra phải `git pull` rồi gộp. Thật sự cần ghi đè branch **của riêng bạn** thì dùng `--force-with-lease`, nó dừng lại nếu có người khác vừa đẩy.
- [ ] Không có gì, chỉ chậm hơn :: Đây là cách mất code phổ biến nhất trong nhóm.
:::

:::hoi loi-2 tay
Lỡ commit một API key, rồi xóa ở commit sau. Đã an toàn chưa?
- [ ] An toàn, bản mới nhất không còn key :: Lịch sử vẫn còn nguyên commit cũ.
- [x] Chưa. Phải thu hồi key đó ngay :: Bot quét GitHub tìm thấy key trong vài phút. Xóa khỏi lịch sử cũng nên làm, nhưng thu hồi key mới là việc đầu tiên.
- [ ] An toàn nếu repo riêng tư :: Repo có thể thành công khai, và mọi người có quyền đều thấy.
:::

# 8. Bài tập
> Ba bài đều là việc thật của một nhóm.

:::baitap ten-commit thu-tu-review rebase
:::

# 9. Kiểm tra
> Nghĩ về lần làm bài tập nhóm gần nhất.

:::giaithich giai-thich
Vì sao khi gộp hai bản sửa, Git cần cả bản gốc chung?
- Chỉ có hai bản khác nhau thì không biết bên nào đã sửa, bên nào giữ nguyên.
- So từng bản với bản gốc sẽ biết ai đổi dòng nào.
- Chỉ một bên đổi thì lấy bên đó, hai bên đổi giống nhau thì lấy một.
- Cả hai cùng đổi khác nhau thì mới là xung đột, cần người quyết.
:::

:::hoi kt-1 tay
Khi nào **không** nên rebase?
- [ ] Khi branch chỉ có một commit, vì không có gì để xếp lại :: Rebase một commit thì đơn giản nhất.
- [x] Khi người khác cũng đang làm việc trên branch đó :: Rebase tạo commit mới với mã mới, bản của họ thành lịch sử khác hẳn.
- [ ] Khi `main` có thay đổi mới :: Đó chính là lúc người ta hay rebase branch riêng của mình.
:::
