---
title: Cloud, thuê gì và trả bao nhiêu
phase: 12
order: 11
summary: Máy ảo, container, hay chỉ một hàm. Ai được đụng vào cái gì. Và viết cả hạ tầng thành file để dựng lại được trong mười phút.
pattern: mô tả thứ muốn có, để máy tính ra việc phải làm
needs: [mo-rong, topo-sort]
mainTask: ke-hoach-ha-tang
lab:
  id: cloud
  title: Từ mong muốn tới việc phải làm
  text: File nói muốn có gì, thực tế đang có gì. Hiệu của hai cái là kế hoạch.
sources:
  - "The Twelve-Factor App | https://12factor.net/ | Mười hai thói quen để ứng dụng chạy được ở bất cứ đâu"
  - "Terraform, Plan | https://developer.hashicorp.com/terraform/cli/commands/plan | Xem trước mọi thay đổi trước khi làm"
---

# 1. Thuê nhà
> Thuê đất tự xây, thuê căn hộ trống, hay ở khách sạn. Càng tiện càng đắt tính theo đêm, càng ít phải sửa ống nước.

:::hoi doan-1 tay
Chatbot nội bộ, 300 lượt mỗi ngày, ban đêm không ai dùng. Thuê gì cho đỡ tốn?
- [ ] Một máy chủ có GPU chạy 24 giờ mỗi ngày, để tự chạy model và không phải trả tiền theo token :: Trả tiền cho 23 giờ ngồi không.
- [x] Kiểu trả tiền theo lượt (serverless) cho phần web, và gọi API LLM trả theo token :: Không ai dùng thì gần như không tốn gì.
- [ ] Mười máy nhỏ cho chắc :: 300 lượt mỗi ngày là vài phút một lượt.
:::

:::hoi nhac-1 tay
Nhắc bài Mở rộng. Ứng dụng phải thế nào thì mới thêm bớt máy thoải mái được?
- [x] Không giữ trạng thái trong máy: phiên ở Redis, file ở kho riêng, dữ liệu ở database :: Đây cũng là điều kiện để chạy được trên hầu hết dịch vụ cloud.
- [ ] Viết bằng Go :: Ngôn ngữ nào cũng được.
- [ ] Chạy trên Kubernetes, vì chỉ có Kubernetes mới tự thêm bớt máy được :: Kubernetes không sửa hộ ứng dụng giữ trạng thái.
:::

# 2. Công thức nấu ăn và tủ lạnh
> Công thức nói cần 3 quả trứng. Tủ còn 1. Việc phải làm: mua 2. Đừng viết "mua 3 quả trứng" vào công thức.

Bấm chuột trên trang quản trị thì nhanh, cho tới khi: ai đó hỏi "máy này dùng làm gì?", máy hỏng phải dựng lại, hoặc cần một bản y hệt để thử. **Hạ tầng viết thành file** (*infrastructure as code*) mô tả **thứ muốn có**. Công cụ như Terraform so với thứ đang có rồi tính ra việc phải làm, cho bạn xem trước, rồi mới làm.

# 3. Bốn quyết định
> Tên dịch vụ mỗi hãng một khác, bản chất thì giống nhau.

## Cloud thật ra bán gì

Máy tính của người khác, thuê theo giờ. Ba thứ cơ bản:

- **Tính toán**: máy để chạy code.
- **Lưu trữ**: ổ đĩa, kho file, database.
- **Mạng**: để mọi thứ nói chuyện với nhau và với khách.

Mọi dịch vụ có tên lạ đều là ba thứ đó, cộng thêm phần **người khác lo giúp** một số việc. Lo giúp càng nhiều thì càng đắt mỗi đơn vị, nhưng bạn đỡ công.

## Tính tay tiền một tháng

| Thứ | Giá giả định | Mỗi tháng |
|---|---|---|
| 2 container nhỏ chạy web, luôn bật | 0,03 đô mỗi giờ mỗi cái | $2 \times 0{,}03 \times 730 = 44$ |
| Database có quản lý, cỡ nhỏ | 0,05 đô mỗi giờ | 37 |
| 50 GB file | 0,023 đô mỗi GB | 1 |
| 200 GB dữ liệu đi ra | 0,09 đô mỗi GB | 18 |
| **Tổng** | | **100 đô** |

Để ý dòng cuối: dữ liệu **đi ra** đắt gấp bốn lần tiền giữ nó cả tháng. Còn máy GPU quên tắt, 2 đô mỗi giờ, thì hết tháng là 1460 đô.


**1. Chạy code ở đâu?**

| Kiểu | Bạn lo | Hợp khi |
|---|---|---|
| Máy ảo | Mọi thứ từ hệ điều hành trở lên | Cần toàn quyền, tải đều |
| Container có quản lý | Image và cấu hình | Hầu hết ứng dụng web và worker |
| Hàm serverless | Chỉ code | Tải lác đác, việc ngắn. Lần đầu gọi chậm vì phải khởi động |
| Kubernetes | Rất nhiều thứ | Nhiều dịch vụ, có người chuyên lo |

**2. Dữ liệu ở đâu?** Dùng database **có quản lý**: họ lo sao lưu và vá lỗi. File thì để kho đối tượng (S3, GCS), rẻ và gần như không mất.

**3. Ai được làm gì (*IAM*)?** Mỗi dịch vụ một danh tính riêng, quyền ít nhất. Luật: mặc định cấm, cấm rõ ràng thắng cho phép. Đừng tạo khóa dài hạn rồi chép quanh, hãy để cloud tự cấp quyền tạm thời cho máy.

**4. Đặt ở vùng nào?** Gần người dùng thì nhanh: ánh sáng đi trong cáp cũng mất thời gian. Dữ liệu cá nhân thì còn phải xem quy định về chuyển ra nước ngoài.

**Tiền hay mất ở đâu:** máy quên tắt, dữ liệu **đi ra** khỏi cloud, log giữ mãi mãi, môi trường thử to bằng môi trường thật. Việc đầu tiên khi mở tài khoản: **đặt cảnh báo ngân sách**, bật xác thực hai lớp, và không dùng tài khoản gốc hằng ngày.

:::hoi vi-sao tay
Serverless tính tiền theo lượt. Khi nào nó **đắt hơn** thuê máy?
- [x] Khi tải đều và lớn: máy thuê được dùng gần hết công suất :: Có một điểm hòa vốn, bài tập đầu tiên tính nó.
- [ ] Không bao giờ :: Giá mỗi giây tính toán của nó cao hơn nhiều.
- [ ] Khi tải rất ít, vì mỗi lượt lẻ thì giá cao hơn :: Lúc đó nó rẻ nhất.
:::

# 4. Tính ra kế hoạch
> Muốn có gì, đang có gì. Sửa cấu hình để xem khi nào phải phá đi làm lại.

:::thuat khoa=ke-hoach-ha-tang
## So hai danh sách
goi: ke_hoach(muon, co)
nhap: muon = {"mang": "10.0", "db": "to", "web": "v2"} :: Trong file: tên → cấu hình
nhap: co = {"mang": "10.0", "db": "nhỏ", "web": "v1", "may-cu": "x"} :: Đang có thật
mau: Dựng từ số không | co={}
mau: Đổi dải mạng | muon={"mang": "10.9", "db": "nhỏ", "web": "v1"} | co={"mang": "10.0", "db": "nhỏ", "web": "v1"}
kiem: len(muon) <= 6 and len(co) <= 6 and set(muon) <= {"mang", "db", "web"} :: Tới 6 thứ; trong file chỉ dùng mang, db, web.
ve: tu muon | sang=[t] if t in muon else [] | ten=Trong file
ve: tu co | sang=[t] if t in co else [] | ten=Đang có
ve: bang viec | cot=["thứ", "việc", "vì sao"] | o=(len(viec) - 1, 1) if viec else None | ten=Kế hoạch
---
CAN = {"mang": [], "db": ["mang"], "web": ["mang", "db"]}
PHA = {"mang"}
#%%
def ke_hoach(muon, co):
    viec, lam_lai, t = [], set(), None
    for t in ["mang", "db", "web"]:
        if t not in muon:
            continue
        keo = [c for c in CAN[t] if c in lam_lai]
        if t not in co:  #= Đã có chưa  #: || "{t}" chưa có. || "{t}" có rồi, xem có khác không.
            viec.append([t, "tạo", "chưa có"])  #= Tạo mới  #: Tạo "{t}"{' sau khi có ' + ', '.join(CAN[t]) if CAN[t] else ''}.
        elif keo or (muon[t] != co[t] and t in PHA):
            lam_lai.add(t)
            viec.append([t, "PHÁ VÀ LÀM LẠI", "kéo theo từ " + keo[0] if keo else "không sửa tại chỗ được"])  #= Thứ không sửa tại chỗ được  #: "{t}": {'nằm trong ' + keo[0] + ' vừa bị làm lại' if keo else 'đổi dải mạng là phải tạo mạng mới'}. ĐỌC KỸ dòng này trước khi bấm đồng ý.
        elif muon[t] != co[t]:
            viec.append([t, "sửa", f"{co[t]} → {muon[t]}"])  #= Sửa tại chỗ  #: "{t}": đổi {co[t]} thành {muon[t]}.
    for t in [x for x in co if x not in muon]:
        viec.append([t, "xóa", "không còn trong file"])  #= Thừa thì xóa  #: "{t}" đang chạy mà không ai khai báo. Máy bị quên, hoặc ai đó bấm tay.
    t = None
    return len(viec)  #: {len(viec)} việc.{' Có database trong danh sách phá: DỪNG LẠI, dữ liệu sẽ mất.' if 'db' in lam_lai else ' Chưa có gì bị đụng tới, đây mới là bản xem trước.'}
:::

# 5. Tự code: máy tính kế hoạch
> So, xếp thứ tự theo phụ thuộc, và báo động khi sắp xóa dữ liệu.

:::code ke-hoach-ha-tang
:::

# 6. Trong AI: thuê GPU hay gọi API
> Giá thật đổi hằng tháng, nên đoạn này để bạn tự điền. Hình dạng của câu trả lời thì không đổi.

:::chay thue_hay_goi.py
GIA_API_VAO, GIA_API_RA = 0.5, 2.0  #: Đô mỗi triệu token. Số giả định, thay bằng giá hôm nay.
GPU_GIO, TOKEN_GIAY = 2.0, 1500  #: Đô mỗi giờ thuê GPU, và số token sinh ra mỗi giây khi chạy theo lô.
VAO, RA = 1500, 300  #: Token mỗi lượt hỏi.
def api(luot):  #: Gọi API: dùng bao nhiêu trả bấy nhiêu.
    return luot * (VAO * GIA_API_VAO + RA * GIA_API_RA) / 1e6
def tu_chay(luot, ban=0.6, it_nhat=2):  #: Tự chạy: trả tiền theo giờ, dù có khách hay không.
    suc = TOKEN_GIAY * ban * 86400  #: Mỗi máy một ngày sinh được bao nhiêu token, khi chỉ bận 60%.
    may = max(it_nhat, -(-luot * RA // suc))  #: Làm tròn lên, và ít nhất 2 máy để hỏng một còn một.
    return may * GPU_GIO * 24, may
print(f"{'lượt mỗi ngày':>14}{'API, đô/ngày':>14}{'tự chạy, đô/ngày':>18}{'GPU':>5}   rẻ hơn")
for luot in (1000, 10_000, 50_000, 200_000, 1_000_000):
    a = api(luot)
    b, m = tu_chay(luot)
    print(f"{luot:14,}{a:14.2f}{b:18.2f}{int(m):5}   {'API' if a < b else 'tự chạy'}")  #: Ít khách thì API rẻ hơn hẳn, vì GPU vẫn tính tiền lúc ngồi không.
print("\nchưa tính: người trực GPU, model nhỏ hơn có thể trả lời kém hơn, và dữ liệu có được phép gửi ra ngoài không")
:::

Phần lớn sản phẩm nằm ở mấy dòng đầu, nơi gọi API rẻ hơn nhiều. Tự chạy chỉ đáng khi lượng đủ lớn **và đều**, hoặc khi dữ liệu không được ra khỏi nhà.

# 7. Lỗi hay gặp
> Hóa đơn cuối tháng.

:::hoi loi-1 tay
Khóa cloud có toàn quyền bị lộ lên GitHub tối thứ bảy. Sáng thứ hai có gì?
- [x] Hàng trăm máy GPU đào tiền ảo ở mọi vùng, hóa đơn rất lớn :: Phòng: khóa chỉ có quyền ít nhất, cảnh báo ngân sách, hạn mức số máy, và không dùng khóa dài hạn.
- [ ] Không có gì, cuối tuần không ai để ý :: Máy quét không nghỉ cuối tuần.
- [ ] Không có gì, vì cloud tự phát hiện khóa bị lộ rồi khóa lại ngay :: Đôi khi họ phát hiện, đừng trông vào đó.
:::

:::hoi loi-2
Quyền: cấm thắng cho. In ra gì?
```
luat = [("cho", "s3:*"), ("cấm", "s3:Delete*")]
from fnmatch import fnmatch
def duoc(viec):
    khop = [k for k, m in luat if fnmatch(viec, m)]
    return "cho" in khop and "cấm" not in khop
print(duoc("s3:Get"), duoc("s3:DeleteObject"), duoc("ec2:Run"))
```
- [x] True False False :: Cấm rõ ràng luôn thắng, và thứ không được nhắc tới thì mặc định là cấm.
- [ ] True True False :: Luật cấm khớp với DeleteObject.
- [ ] True False True :: ec2 không có luật nào cho.
:::

# 8. Bài tập
> Bài cuối là việc Kubernetes làm hàng nghìn lần mỗi ngày: xếp container vào máy.

:::baitap tien-cloud iam xep-may
:::

# 9. Kiểm tra
> Nhớ thuê đất, căn hộ và khách sạn.

:::giaithich giai-thich
Bạn đưa chatbot của nhóm lên cloud lần đầu. Chọn gì, và phòng những rủi ro nào ngay từ ngày đầu?
- Tải ít và lác đác thì container hoặc hàm trả theo lượt, database có quản lý, file ở kho đối tượng, gọi API LLM.
- Mỗi dịch vụ một danh tính, quyền ít nhất, không khóa dài hạn, xác thực hai lớp.
- Đặt cảnh báo ngân sách trước khi tạo bất cứ thứ gì.
- Viết hạ tầng thành file, xem kế hoạch trước khi áp dụng, chú ý mọi dòng xóa hoặc làm lại có dữ liệu.
:::

:::hoi kt-1 tay
Kế hoạch in ra: "db: phá và làm lại, vì đổi tên". Bạn đang vội. Làm gì?
- [ ] Đồng ý, vì công cụ tự tạo lại database với tên mới ngay sau đó, dữ liệu bên trong sẽ được chép sang :: Tạo lại một database **trống**.
- [x] Dừng. Đổi tên trong file thì phải báo cho công cụ biết đó là cùng một thứ, và bật khóa chống xóa cho database :: Đây là cách mất dữ liệu kinh điển của nghề này.
- [ ] Tự vào trang quản trị sửa tay :: File và thực tế sẽ lệch nhau, lần sau còn rối hơn.
:::
