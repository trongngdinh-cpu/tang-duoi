---
title: CI/CD, đưa code lên mà không run tay
phase: 12
order: 6
summary: Từ lúc bấm push tới lúc người dùng thấy bản mới, không ai phải gõ lệnh trên máy chủ. Hỏng thì tự lùi. Phát hành 10 lần một ngày an toàn hơn 1 lần một tháng.
pattern: một gói build một lần, đi qua các cổng, lùi được bất cứ lúc nào
needs: [hang-doi, docker, git-nhom, hoi-quy-prompt]
mainTask: cuon-len
lab:
  id: ci-cd
  title: Thay từng máy một
  text: Bốn máy chạy bản cũ. Thay dần bằng bản mới mà không lúc nào thiếu máy.
videos:
  - "scEDHsr3APg | DevOps CI/CD Explained in 100 Seconds | Fireship | Cả video | Hình dung cả đường ống trước khi viết file workflow. | CI chặn được loại lỗi nào, và để lọt loại nào?"
sources:
  - "GitHub Actions documentation | https://docs.github.com/en/actions | Chính web này được test và phát hành bằng nó"
  - "DORA, software delivery metrics | https://dora.dev/guides/dora-metrics/ | Đo tốc độ và độ ổn định của việc phát hành"
---

# 1. Thay bánh khi xe đang chạy
> Xe đua thay bốn bánh trong hai giây vì mỗi người một việc và đã tập nghìn lần.

:::hoi doan-1 tay
Nhóm A phát hành mỗi tháng một lần, 80 thay đổi. Nhóm B mỗi ngày 4 lần, mỗi lần một thay đổi. Nhóm nào dễ gặp sự cố kéo dài hơn?
- [x] Nhóm A: hỏng thì phải tìm thủ phạm trong 80 thay đổi, và lùi là mất cả 80 :: Nhóm B hỏng thì biết ngay là do thay đổi vừa rồi.
- [ ] Nhóm B: phát hành 4 lần mỗi ngày thì số lần có thể gây ra sự cố nhiều gấp cả trăm lần :: Nhiều lần nhỏ, mỗi lần ít rủi ro và dễ lùi.
- [ ] Như nhau :: Số liệu của DORA nhiều năm cho thấy phát hành thường xuyên đi cùng với ổn định hơn.
:::

:::hoi nhac-1 tay
Nhắc bài Hồi quy prompt. Trong một dự án AI, cổng CI cần chặn thêm cái gì ngoài test thường?
- [x] Điểm đánh giá: tiêu chí an toàn hỏng một ca là chặn, chất lượng tụt có bằng chứng là chặn :: Prompt và model cũng là code.
- [ ] Không cần gì thêm: test thường mà xanh hết thì phần gọi model cũng chạy đúng :: Test xanh mà bot trả lời dở thì vẫn là hỏng.
- [ ] Số dòng code :: Không nói lên gì.
:::

# 2. Dây chuyền có trạm kiểm
> Lon nước đi qua: cân, soi kim loại, dán nhãn, cân lại. Không đạt ở đâu thì rớt ra ở đó.

**CI** (*continuous integration*): mỗi lần push, máy tự kiểm. **CD** (*continuous delivery*): qua hết cổng thì tự lên. Thứ đi trên dây chuyền là **một gói duy nhất** (image Docker), build đúng một lần. Môi trường thử và môi trường thật dùng **cùng một gói**, chỉ khác cấu hình.

# 3. Một dây chuyền đủ dùng
> Rẻ và nhanh đứng trước, đắt và chậm đứng sau.

## Đưa code lên bằng tay thì hỏng ở đâu

Tối thứ sáu: nối vào máy chủ, `git pull`, cài thư viện, khởi động lại. Quên chạy test. Quên một biến môi trường. Bản cũ đã bị ghi đè nên không lùi được. Hai người cùng làm thì không ai biết máy chủ đang chạy bản nào.

Viết các bước đó thành **file**, để máy làm y như nhau mỗi lần. Một workflow GitHub Actions trông thế này:

```yaml
on: { push: { branches: [main] } }     # chạy mỗi khi có code mới vào nhánh main
jobs:
  test:
    runs-on: ubuntu-latest             # một máy ảo sạch, dùng xong vứt
    steps:
      - uses: actions/checkout@v7      # lấy code về
      - run: pip install -r requirements.txt
      - run: pytest                    # lệnh nào trả mã khác 0 thì cả job đỏ
  deploy:
    needs: test                        # chỉ chạy khi job test xanh
    runs-on: ubuntu-latest
    steps:
      - run: ./dua_len.sh
```

Chữ `needs` là cái cổng: test đỏ thì `deploy` không bao giờ chạy. Đó là toàn bộ sự khác biệt giữa "nhớ chạy test nhé" và "không thể quên chạy test".


```
push → lint, type (10 giây) → test đơn vị (1 phút) → build image, gắn mã commit
     → test tích hợp với PostgreSQL thật → đánh giá 50 ca → lên môi trường thử
     → kiểm khói → thả 5% khách → 100%
```

**Bốn cách thay bản cũ bằng bản mới:**
- **Tắt rồi bật.** Có vài phút không phục vụ được.
- **Cuốn dần (*rolling*).** Thay từng máy. Có lúc **hai phiên bản cùng chạy**, nên chúng phải hiểu nhau.
- **Xanh và xanh dương (*blue-green*).** Dựng sẵn cả cụm mới, chuyển đường một phát, lùi cũng một phát. Tốn gấp đôi máy trong chốc lát.
- **Canary.** Thả ít khách trước, bài Giám sát đã học.

**Tắt cho tử tế.** Máy cũ nhận tín hiệu `SIGTERM` thì: báo "đừng gửi khách mới cho tôi", làm nốt việc đang dở, rồi mới thoát. Không có bước này thì mỗi lần phát hành là vài chục khách đứt kết nối giữa câu.

**Hai loại kiểm sức khỏe.** *Sống* (*liveness*): tiến trình có bị treo không, treo thì khởi động lại. *Sẵn sàng* (*readiness*): đã nối được database, nạp xong model chưa, chưa thì đừng gửi khách tới. Lẫn hai cái này là lỗi kinh điển: database chậm một chút, mọi máy bị cho là chết và **cùng khởi động lại**.

**Cờ tính năng (*feature flag*).** Đưa code lên khác với bật tính năng. Code lên trong trạng thái tắt, bật cho 1% bằng một cấu hình, hỏng thì tắt trong một giây.

:::hoi vi-sao tay
Vì sao phải build image **một lần** rồi dùng cho mọi môi trường, thay vì mỗi nơi build lại?
- [ ] Cho nhanh: build một lần mất 5 phút, build ba nơi thì mất 15 phút :: Nhanh hơn thật, nhưng không phải lý do chính.
- [x] Vì build lại có thể ra thứ khác: một thư viện vừa ra bản mới lúc 3 giờ chiều :: Thứ đã qua test phải đúng là thứ được đem chạy, từng byte một.
- [ ] Vì Docker bắt buộc :: Docker không cấm.
:::

# 4. Cuốn dần qua bốn máy
> Bản mới hỏng thì dừng ở đâu? Thử mẫu thứ hai.

:::thuat khoa=cuon-len
## Thay từng máy
goi: cuon(so_may, them, moi_khoe)
nhap: so_may = 4 :: Số máy cần có
nhap: them = 1 :: Được bật dư mấy máy
nhap: moi_khoe = True :: Bản mới có khỏe không (True hoặc False)
mau: Bản mới không lên nổi | moi_khoe=False
mau: Thay hai máy một lúc | them=2 | so_may=6
kiem: 1 <= so_may <= 8 and 1 <= them <= 3 and moi_khoe in (True, False) :: Từ 1 tới 8 máy, dư 1 tới 3 máy.
ve: hang may | sang=vua | ten=Các máy đang có
ve: tu {"đang phục vụ được": sum(m in ("cũ", "mới") for m in may), "cần ít nhất": so_may, "kết quả": kq} | ten=Trạng thái
---
def cuon(so_may, them, moi_khoe):
    may, vua, kq = ["cũ"] * so_may, [], "đang thay"
    while "cũ" in may:
        n = min(them, may.count("cũ"))
        may = may + ["mới?"] * n
        vua = list(range(len(may) - n, len(may)))  #= Bật thêm máy mới  #: Bật {n} máy bản mới. Chưa gửi khách tới, chờ nó báo sẵn sàng.
        if not moi_khoe:  #= Máy mới có sẵn sàng không  #: || Hết giờ chờ mà vẫn chưa sẵn sàng. || Sẵn sàng rồi, bắt đầu nhận khách.
            may = [m for m in may if m != "mới?"]
            vua = []
            kq = "đã lùi"
            return kq  #= Dừng lại và gỡ máy mới  #: Gỡ máy hỏng. {so_may} máy cũ chưa hề bị đụng tới, khách không biết gì.
        may = ["mới" if m == "mới?" else m for m in may]
        vua = [i for i, m in enumerate(may) if m == "cũ"][:n]  #= Cho máy cũ nghỉ  #: Báo {n} máy cũ thôi nhận khách mới, làm nốt việc đang dở.
        for i in reversed(vua):
            may.pop(i)
        vua = []  #= Tắt máy cũ  #: Còn {may.count('cũ')} cũ, {may.count('mới')} mới. Hai phiên bản đang chạy song song{'.' if 'cũ' in may else ' đã hết.'}
    kq = "xong"
    return kq  #: Thay xong. Không lúc nào có dưới {so_may} máy phục vụ.
:::

# 5. Tự code: bộ điều khiển cuốn dần
> Bật, chờ sẵn sàng, tắt tử tế, tự lùi khi hỏng.

:::code cuon-len
:::

# 6. Trong AI: chính web này
> Mỗi lần có bài mới, GitHub chạy hết mọi test rồi mới phát hành. Đây là một phần file thật, rút gọn.

```
on: { push: { branches: [main] } }
jobs:
  test:
    steps:
      - uses: actions/checkout@v7
      - run: npm ci && npx vitest run          # mọi bài tập, mọi đoạn code mẫu, chạy bằng Python thật
      - run: npm run build && npx playwright test   # mở từng trang bằng trình duyệt thật
  deploy:
    needs: test                                 # test đỏ thì không bao giờ tới đây
```

:::chay cang_nho_cang_an_toan.py
import random
r = random.Random(0)
def thang(moi_lan, p_hong=0.03, tim_moi=0.25):  #: 300 thay đổi trong tháng, mỗi thay đổi có 3% gây sự cố. Gom `moi_lan` thay đổi vào một lần phát hành.
    gio_hong = su_co = 0
    for _ in range(300 // moi_lan):
        hong = sum(r.random() < p_hong for _ in range(moi_lan))  #: Lần phát hành này có mấy thay đổi hỏng.
        if not hong:
            continue
        su_co += 1
        gio_hong += 0.1  #: Thời gian phát hiện.
        gio_hong += tim_moi * moi_lan ** 0.5 if moi_lan > 1 else 0.05  #: Tìm thủ phạm: gom càng nhiều càng khó lần ra. Chỉ có một thay đổi thì biết ngay.
        gio_hong += hong * 0.2  #: Sửa từng cái.
    return su_co, gio_hong
print(f"{'gom mấy thay đổi':>17}{'số lần phát hành':>18}{'lần có sự cố':>14}{'giờ hỏng':>10}")
for k in (1, 5, 25, 100):
    g = [thang(k) for _ in range(300)]  #: Mô phỏng 300 tháng rồi lấy trung bình.
    a = sum(x for x, _ in g) / 300
    b = sum(x for _, x in g) / 300
    print(f"{k:17}{300 // k:18}{a:14.1f}{b:10.1f}")
:::

Gom 100 thay đổi thì ít lần phát hành hơn, nhưng gần như lần nào cũng có sự cố. Phát hành từng cái nhỏ thì nhiều lần có sự cố hơn, nhưng mỗi lần rất ngắn và biết ngay thủ phạm, nên tổng số giờ hỏng chỉ bằng một phần ba.

# 7. Lỗi hay gặp
> Bản cũ và bản mới gặp nhau.

:::hoi loi-1 tay
Bản mới gửi vào hàng đợi việc có dạng `{"file_id": 7}`, bản cũ dùng `{"file": 7}`. Phát hành kiểu cuốn dần. Chuyện gì xảy ra?
- [x] Worker cũ nhận việc mới và hỏng, worker mới nhận việc cũ và hỏng :: Như đổi cột trong database: bản trung gian phải **đọc được cả hai**, lần sau mới bỏ dạng cũ.
- [ ] Không sao, chỉ lệch nhau vài phút rồi máy nào cũng lên bản mới hết :: Vài phút là vài nghìn việc vào hàng chết.
- [ ] CI sẽ bắt được :: CI chỉ chạy một phiên bản mỗi lần.
:::

:::hoi loi-2
Cờ tính năng và giá trị mặc định. In ra gì?
```
co = {}
def bat(ten, khach):
    return hash_gia(ten, khach) < co.get(ten, 100)
hash_gia = lambda t, k: 42
print(bat("model_moi", "Lan"))
```
- [x] True :: Quên cấu hình là tính năng **bật cho mọi người**. Mặc định của cờ phải là tắt.
- [ ] False :: 42 nhỏ hơn 100.
- [ ] KeyError :: `get` có giá trị mặc định.
:::

# 8. Bài tập
> Bài cuối tìm thứ tự chạy các bước sao cho biết hỏng sớm nhất.

:::baitap co-tinh-nang tuong-thich thu-tu-ci
:::

# 9. Kiểm tra
> Nhớ đội thay bánh xe đua.

:::giaithich giai-thich
Mô tả đường đi của một thay đổi từ lúc bạn push tới lúc người dùng thấy. Chỗ nào nó có thể bị chặn, và khi hỏng thì lùi thế nào?
- Các cổng xếp từ rẻ tới đắt: lint, test đơn vị, build một lần, test tích hợp, đánh giá chất lượng AI.
- Cùng một image đi qua mọi môi trường, chỉ khác cấu hình.
- Thay dần từng máy: bật máy mới, chờ sẵn sàng, cho máy cũ làm nốt rồi mới tắt.
- Hỏng thì giữ nguyên máy cũ, hoặc tắt cờ tính năng, vì hai phiên bản luôn tương thích với nhau.
:::

:::hoi kt-1 tay
Kiểm "sống" của bạn gọi thử database. Database chậm 30 giây lúc sao lưu. Chuyện gì xảy ra?
- [ ] Không sao :: Hãy nghĩ xem ai đọc kết quả của phép kiểm đó.
- [x] Mọi máy web bị coi là chết và bị khởi động lại cùng lúc: chậm biến thành sập :: "Sống" chỉ kiểm chính tiến trình. Chuyện database để cho "sẵn sàng".
- [ ] Chỉ database bị khởi động lại, vì chính nó là thứ đang chậm :: Máy web mới là thứ bị giết.
:::
