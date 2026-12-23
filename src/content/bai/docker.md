---
title: Docker, đóng gói cả môi trường
phase: 12
order: 2
summary: "\"Máy em chạy được mà.\" Đóng cả Python, thư viện và code vào một gói, chạy ở đâu cũng giống nhau. Và xếp lớp sao cho build lại chỉ mất vài giây."
pattern: thứ ít đổi để trước, thứ hay đổi để sau
needs: [fastapi, module-venv, tien-trinh]
mainTask: cache-lop
lab:
  id: docker
  title: Lớp nào phải build lại
  text: Sửa một dòng code. Dockerfile xếp khéo thì 2 giây, xếp vụng thì hơn một phút rưỡi.
videos:
  - "8fi7uSYlOdc | Containers From Scratch • Liz Rice • GOTO 2018 | GOTO Conferences | Cả video | Viết một container bằng vài chục dòng Go ngay trên sân khấu. | Sau khi xem, container còn giống \"máy ảo nhẹ\" không?"
sources:
  - "Docker, Building best practices | https://docs.docker.com/build/building/best-practices/ | Thứ tự lệnh, multi-stage, người dùng không phải root"
  - "Docker, Build cache | https://docs.docker.com/build/cache/ | Khi nào một lớp phải build lại"
---

# 1. Chuyển nhà
> Cách một: tháo từng món, sang nhà mới lắp lại, thiếu con ốc. Cách hai: nhấc cả căn phòng đặt lên xe.

:::hoi doan-1 tay
Code chạy tốt trên máy bạn, lên máy chủ thì lỗi. Code giống hệt. Khác cái gì?
- [ ] Không thể xảy ra: code giống hệt nhau thì máy nào cũng phải cho ra cùng một kết quả :: Rất hay xảy ra.
- [x] Mọi thứ quanh code: bản Python, bản thư viện, thư viện hệ thống, biến môi trường, đường dẫn :: venv chỉ giữ được thư viện Python. Docker giữ hết, trừ nhân hệ điều hành.
- [ ] Tốc độ mạng :: Gây chậm, ít khi gây lỗi import.
:::

:::hoi nhac-1 tay
Nhắc bài Tiến trình. Container có phải một máy ảo không?
- [x] Không, nó là một **tiến trình bình thường** bị nhân hệ điều hành che mắt :: Nó chỉ thấy file, mạng, tiến trình của riêng nó. Vì vậy khởi động mất chưa tới một giây.
- [ ] Có, bên trong là một máy tính đầy đủ, có nhân và hệ điều hành riêng của nó :: Máy ảo mới có nhân riêng. Container dùng chung nhân với máy chủ.
- [ ] Là một thư mục nén :: Đó là image, thứ để tạo ra container.
:::

# 2. Bánh nhiều lớp
> Làm bánh cưới năm tầng. Khách đổi ý về màu kem ở tầng trên cùng. Không ai nướng lại tầng dưới.

- **Dockerfile**: công thức.
- **Image**: cái bánh đã làm xong, đóng băng, không sửa được. Gồm nhiều **lớp** chồng lên nhau, mỗi lệnh một lớp.
- **Container**: một miếng đang ăn. Lấy image, đặt thêm một lớp mỏng ghi được ở trên cùng, rồi chạy.

Vứt container là mất lớp mỏng đó. Vì vậy dữ liệu cần giữ phải nằm ở **volume** hoặc database, không nằm trong container.

# 3. Một Dockerfile tử tế
> Mỗi dòng ở đây đều có lý do.

## Vấn đề

"Trên máy em chạy được mà!" Máy bạn có Python 3.14, có thư viện hệ thống cài từ năm ngoái mà bạn quên mất. Máy chủ có Python 3.11 và không có thư viện đó.

`requirements.txt` chỉ ghi gói Python. **Docker** đóng gói **cả**: phiên bản Python, thư viện hệ thống, gói Python, và code. Chạy được ở đây thì chạy được ở kia.

Container không phải máy ảo. Máy ảo giả lập cả phần cứng và chạy một hệ điều hành riêng, nặng vài GB. Container chỉ là một tiến trình bình thường, được nhân Linux cho xem một hệ thống file riêng và một mạng riêng. Vì vậy bật lên trong một phần giây.

Vài lệnh dùng hằng ngày:

```
docker build -t web .              # làm image từ Dockerfile ở thư mục này
docker run -p 8000:8000 web        # chạy, nối cổng 8000 của máy vào cổng 8000 bên trong
docker logs -f <tên>               # xem log
docker exec -it <tên> sh           # chui vào bên trong xem
docker compose up                  # bật cả nhóm: web, database, Redis
```


```
FROM python:3.14-slim AS build
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/goi -r requirements.txt

FROM python:3.14-slim
RUN useradd --create-home chay
COPY --from=build /goi /usr/local
WORKDIR /app
COPY src/ src/
USER chay
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Thứ tự.** Mỗi lớp có một khóa, tính từ *khóa lớp trước + chữ của lệnh + nội dung file được chép vào*. Một lớp đổi thì **mọi lớp sau nó** phải làm lại. `requirements.txt` cả tháng mới đổi, code đổi mỗi giờ, nên chép `requirements.txt` và cài thư viện **trước**, chép code **sau**.

**Hai chặng.** Chặng đầu có trình biên dịch, file tạm. Chặng sau chỉ lấy thành phẩm. Image nhỏ đi vài lần, và ít thứ để bị tấn công.

**Không chạy bằng root.** Nếu bị chiếm thì kẻ xấu chỉ có quyền của `chay`.

**Không để bí mật trong image.** `ENV API_KEY=...` hay `COPY .env` là ai có image cũng đọc được, kể cả khi lớp sau đã xóa: **lớp cũ vẫn còn đó**.

**Bản cụ thể.** `python:3.14-slim` chứ không phải `latest`. Cẩn thận hơn thì ghim theo mã băm `@sha256:...`.

**Nhiều container cùng chạy** thì mô tả bằng `compose.yaml`: web, database, Redis, worker. Mỗi cái một tên, gọi nhau bằng tên đó: `postgresql://db:5432`.

:::hoi vi-sao tay
`depends_on: [db]` nghĩa là web khởi động sau khi database **sẵn sàng**?
- [ ] Đúng vậy, Docker tự thử kết nối vào database, được rồi mới cho web khởi động, nên code không phải chờ hay thử lại :: Mặc định nó chỉ chờ database **bắt đầu**, chưa chắc đã nhận kết nối.
- [x] Không, chỉ sau khi database bắt đầu. Muốn chờ sẵn sàng thì cần healthcheck và `condition: service_healthy` :: Và ứng dụng vẫn nên tự thử lại khi chưa nối được.
- [ ] Nghĩa là web nằm chung container với db :: Hai container riêng.
:::

# 4. Lớp nào phải làm lại
> Vừa sửa một dòng code. Đổi thứ tự lệnh để thấy khác biệt.

:::thuat khoa=cache-lop
## Build lại sau khi sửa
goi: build(thu_tu, vua_sua)
nhap: thu_tu = ["FROM python", "COPY requirements", "RUN pip install", "COPY code"] :: Các lệnh theo thứ tự
nhap: vua_sua = "code" :: File vừa sửa: code hoặc requirements
mau: Xếp vụng, chép hết rồi mới cài | thu_tu=["FROM python", "COPY code", "COPY requirements", "RUN pip install"]
mau: Thêm một thư viện | vua_sua="requirements"
kiem: 1 <= len(thu_tu) <= 6 and all(l in GIAY for l in thu_tu) and vua_sua in ("code", "requirements") :: Chỉ dùng bốn lệnh có sẵn; file vừa sửa là code hoặc requirements.
ve: bang [[l, GIAY[l], kq.get(j, "")] for j, l in enumerate(thu_tu)] | cot=["lệnh", "giây nếu làm", "lần này"] | tu=[(i, c) for c in range(3)] if i is not None else [] | ten=Các lớp, từ dưới lên
ve: tu {"khóa lớp trước còn nguyên": nguyen, "tổng giây": tong} | ten=Trạng thái
---
GIAY = {"FROM python": 8, "COPY requirements": 1, "RUN pip install": 95, "COPY code": 2}
#%%
def build(thu_tu, vua_sua):
    kq, nguyen, tong, i = {}, True, 0, None
    for i, lenh in enumerate(thu_tu):  #= Xét từng lệnh
        if nguyen and lenh == "COPY " + vua_sua:  #= Lệnh này có chép file vừa sửa không  #: || Có: nội dung đổi nên khóa của lớp này đổi. || {'Không, và các lớp dưới còn nguyên.' if nguyen else 'Không cần xét nữa: lớp dưới đã đổi thì lớp này chắc chắn phải làm lại.'}
            nguyen = False
        if nguyen:
            kq[i] = "dùng lại"  #= Khóa giống lần trước: lấy sẵn  #: "{lenh}": 0 giây.
        else:
            kq[i] = "làm lại"
            tong += GIAY[lenh]  #= Khóa khác: phải làm lại  #: "{lenh}": {GIAY[lenh]} giây{', chỉ vì nó nằm sau lớp đã đổi' if lenh != 'COPY ' + vua_sua else ''}.
    i = None
    return tong  #: Tổng {tong} giây.{' Sửa một dòng code mà phải cài lại mọi thư viện.' if tong > 60 and vua_sua == 'code' else ''}
:::

# 5. Tự code: bộ nhớ đệm theo lớp
> Tính khóa cho từng lớp rồi quyết định làm lại hay không.

:::code cache-lop
:::

# 6. Trong AI: một tháng build
> 200 lần đẩy code, thỉnh thoảng mới đổi thư viện. Image AI có thư viện rất nặng nên khác biệt càng lớn.

:::chay mot_thang.py
import random
r = random.Random(0)
GIAY = {"base": 5, "thư viện nặng (torch)": 210, "thư viện nhẹ": 25, "tải model": 90, "code": 2}  #: Mỗi việc mất bao nhiêu giây nếu phải làm lại.
doi = []  #: 200 lần đẩy code trong tháng, mỗi lần đổi những gì.
for _ in range(200):
    d = {"code"}  #: Lần nào cũng đổi code.
    if r.random() < 0.08:
        d |= {"thư viện nhẹ", "tv"}  #: `tv` nghĩa là file `requirements.txt` có đổi.
    if r.random() < 0.01:
        d |= {"thư viện nặng (torch)", "tv"}
    if r.random() < 0.02:
        d.add("tải model")
    doi.append(d)
CACH = {  #: Mỗi lớp là một cặp: (thứ gì đổi thì lớp này hỏng, việc phải làm lại).
    "chép hết rồi cài": [("code", "base"), ("code", "thư viện nặng (torch)"), ("code", "thư viện nhẹ"), ("code", "tải model")],
    "cài rồi mới chép code": [("base", "base"), ("tv", "thư viện nặng (torch)"), ("tv", "thư viện nhẹ"), ("tải model", "tải model"), ("code", "code")],
    "tách riêng nặng, model, nhẹ": [("base", "base"), ("thư viện nặng (torch)", "thư viện nặng (torch)"), ("tải model", "tải model"), ("thư viện nhẹ", "thư viện nhẹ"), ("code", "code")],
}
def giay(cach, d):
    hong, tong = False, 0
    for vi, viec in cach:
        hong = hong or vi in d  #: Một lớp hỏng thì **mọi** lớp sau nó cũng phải làm lại.
        if hong:
            tong += GIAY[viec]
    return tong
for ten, c in CACH.items():
    t = sorted(giay(c, d) for d in doi)  #: Thời gian build của cả 200 lần, xếp từ nhanh tới chậm.
    print(f"{ten:30} thường {t[100]:4} giây   lâu nhất {t[-1]:4} giây   cả tháng {sum(t) / 3600:5.1f} giờ chờ")
:::

Cùng một nội dung image, chỉ đổi thứ tự lệnh. Người phải chờ là bạn, 200 lần.

# 7. Lỗi hay gặp
> Image là tài liệu công khai. Đừng để gì trong đó mà bạn không muốn người khác đọc.

:::hoi loi-1 tay
Dòng 5: `COPY .env .` Dòng 9: `RUN rm .env`. Khóa API trong đó có an toàn không?
- [ ] An toàn, dòng 9 đã xóa file rồi nên image cuối cùng không còn nó nữa :: Xóa ở lớp 9 chỉ là **che** nó đi.
- [x] Không, lớp 5 vẫn chứa nguyên file, ai tải image cũng lấy ra được :: Đưa bí mật vào lúc **chạy** bằng biến môi trường hoặc kho bí mật. Lỡ đẩy lên rồi thì phải đổi khóa ngay.
- [ ] An toàn nếu image để riêng tư :: Riêng tư hôm nay, mai ai đó chép sang chỗ khác.
:::

:::hoi loi-2
Mỗi lệnh một lớp. In ra gì?
```
lop = [{"py": 120}, {"file_tam": 800}, {"file_tam": 0}]
print(sum(sum(l.values()) for l in lop))
```
- [x] 920 :: Tải 800 MB ở lớp này, xóa ở lớp sau, image vẫn nặng thêm 800 MB. Tải, dùng và xóa phải trong **cùng một** lệnh RUN, hoặc dùng hai chặng.
- [ ] 120 :: Người dùng chỉ thấy 120, nhưng phải tải cả 920.
- [ ] 1720 :: File tạm chỉ được ghi một lần.
:::

# 8. Bài tập
> Bài cuối mô phỏng đúng thứ tự mà Compose khởi động các dịch vụ.

:::baitap lop-chong soi-dockerfile thu-tu-khoi-dong
:::

# 9. Kiểm tra
> Nhớ cái bánh năm tầng.

:::giaithich giai-thich
Image, lớp và container là gì? Viết Dockerfile thế nào cho build nhanh, image nhỏ và an toàn?
- Image là chồng lớp chỉ đọc, container là một tiến trình chạy trên image cộng một lớp ghi được, vứt đi là mất.
- Khóa của lớp phụ thuộc lớp trước, chữ lệnh và nội dung file, nên thứ ít đổi để trước.
- Dùng hai chặng để bỏ đồ nghề build, dọn file tạm trong cùng một lệnh.
- Không chạy bằng root, không để bí mật trong image, ghim bản cụ thể.
:::

:::hoi kt-1 tay
Khởi động lại container web thì ảnh người dùng tải lên biến mất. Vì sao?
- [x] Ảnh được ghi vào lớp mỏng của container, container mới thì lớp đó mới :: Ghi vào volume, hoặc tốt hơn là kho file riêng như S3, vì sau này sẽ có nhiều container web.
- [ ] Docker dọn các file lớn mỗi khi khởi động lại để đỡ tốn chỗ :: Nó được thiết kế như vậy.
- [ ] Image quá nhỏ :: Không liên quan.
:::
