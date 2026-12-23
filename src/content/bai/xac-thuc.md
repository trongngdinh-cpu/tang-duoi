---
title: Bạn là ai, và bạn được làm gì
phase: 12
order: 8
summary: Đăng nhập là một chuyện, có quyền hay không là chuyện khác. Mật khẩu lưu thế nào, token ký thế nào, và lỗi hay gặp nhất của mọi API.
pattern: xác thực một lần ở cửa, kiểm quyền ở từng thứ
needs: [do-luong, hash-table, guardrails]
mainTask: jwt
lab:
  id: xac-thuc
  title: Soát vé
  text: Một token tới. Chữ ký, thuật toán, hạn dùng, nơi nhận, rồi mới tới quyền.
videos:
  - "t18YB3xDfXI | An Illustrated Guide to OAuth and OpenID Connect | OktaDev | Cả video | Vẽ từng lượt đi về giữa trình duyệt, ứng dụng và máy chủ đăng nhập. | Access token và ID token dùng cho hai việc nào?"
sources:
  - "OWASP Password Storage Cheat Sheet | https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html | Thuật toán và tham số nên dùng"
  - "RFC 8725, JWT Best Current Practices | https://www.rfc-editor.org/rfc/rfc8725 | Các lỗi đã từng xảy ra với JWT"
---

# 1. Vé xem phim và số ghế
> Soát vé ở cửa: có vé không. Vào trong rồi, ghế nào thì ngồi ghế đó.

:::hoi doan-1 tay
Lan đã đăng nhập, mở `/don/101` thấy đơn của mình. Lan sửa thành `/don/102` và thấy đơn của Nam. Lỗi gì?
- [ ] Lỗi xác thực: Lan chưa thật sự đăng nhập, máy chủ nhận nhầm Lan là Nam nên cho xem đơn của Nam :: Lan đăng nhập đàng hoàng.
- [x] Thiếu kiểm quyền trên từng đối tượng: đã biết là Lan, nhưng không hỏi "đơn 102 có phải của Lan không" :: Lỗi này đứng đầu danh sách rủi ro API của OWASP nhiều năm liền.
- [ ] Mã đơn quá dễ đoán :: Mã khó đoán chỉ làm chậm kẻ xấu, không thay được kiểm quyền.
:::

:::hoi nhac-1 tay
Nhắc bài Guardrails. Agent gọi hàm `xem_don(ma)`. Quyền nên kiểm ở đâu?
- [x] Trong code của hàm, bằng người dùng thật của phiên, không phải tên do model điền :: Bài này xây chính phần đó.
- [ ] Trong prompt, dặn model chỉ gọi hàm với đúng tên người đang chat :: Prompt là lời khuyên.
- [ ] Trong mô tả công cụ :: Model đọc rồi vẫn có thể bị lừa.
:::

# 2. Ổ khóa và chìa khóa phòng
> Khách sạn không giữ bản sao mật khẩu của khách. Nó phát thẻ có hạn, mở đúng một phòng.

- **Xác thực** (*authentication*, 401): bạn là ai?
- **Phân quyền** (*authorization*, 403): bạn có được làm việc này với thứ này không?

Tách hai việc. Xác thực làm một lần ở cửa. Phân quyền làm ở **mọi** nơi chạm vào dữ liệu.

# 3. Ba mảnh ghép
> Mảnh nào cũng có thư viện tốt. Bài tập viết tay để hiểu, sản phẩm thật thì dùng thư viện.

## Vì sao HTTP cần tới chuyện này

HTTP **không nhớ gì**: request thứ hai không biết request thứ nhất là ai gửi. Đăng nhập xong, máy chủ phải đưa cho trình duyệt một thứ gì đó để lần sau chìa ra. Thứ đó gọi là **token**, và ai cầm được nó thì **là** người đó.

**Băm mật khẩu** khác mã hóa: mã hóa thì có khóa để giải ra, còn băm thì chỉ có một chiều. Lúc đăng nhập, máy chủ băm mật khẩu vừa nhập rồi so với bản băm đã lưu. Máy chủ không bao giờ biết mật khẩu thật là gì, và kẻ trộm database cũng vậy.

**Muối** (*salt*) là chuỗi ngẫu nhiên khác nhau cho từng người, trộn vào trước khi băm. Nhờ nó, hai người cùng đặt `123456` vẫn có hai bản băm khác nhau.

:::chay jwt_doc_duoc.py
import base64
import json
def ma(x):  #: JSON → base64, bỏ dấu `=` ở cuối.
    return base64.urlsafe_b64encode(json.dumps(x).encode()).decode().rstrip("=")
token = ma({"alg": "HS256"}) + "." + ma({"sub": "lan", "vai": "sinh viên", "exp": 1798000000}) + ".chu-ky-o-day"
print(token)
than = token.split(".")[1]
print(json.loads(base64.urlsafe_b64decode(than + "=" * (-len(than) % 4))))  #: Không cần khóa nào cả vẫn đọc được. JWT chống **sửa**, không chống **đọc**. Đừng để bí mật trong đó.
:::


**1. Lưu mật khẩu.** Không lưu mật khẩu, cũng không lưu SHA-256 của nó: card đồ họa thử được hàng tỉ SHA-256 mỗi giây. Dùng hàm băm **cố tình chậm**, có **muối** riêng cho từng người: argon2id, scrypt, bcrypt, hoặc PBKDF2 với vài trăm nghìn vòng. Muối làm hai người cùng mật khẩu có hai bản băm khác nhau, nên bảng tính sẵn vô dụng.

**2. Nhớ người đã đăng nhập.** Hai cách:
- **Phiên**: phát một chuỗi ngẫu nhiên, tra trong Redis mỗi lần. Đuổi ai thì xóa một dòng.
- **JWT**: phát một tờ giấy **có chữ ký**, tự nó nói bạn là ai và hết hạn khi nào. Không phải tra đâu cả, nhưng đã phát thì **không thu lại được** cho tới khi hết hạn.

JWT gồm ba phần: `đầu.thân.chữ_ký`, hai phần đầu chỉ là base64, **ai cũng đọc được**. Chữ ký là:

$$
\text{HMAC-SHA256}(\text{khóa bí mật},\ \text{đầu} \,\|\, \texttt{"."} \,\|\, \text{thân})
$$

Vì vậy thường ghép đôi: JWT sống 10 phút, cộng một **refresh token** sống 30 ngày lưu ở máy chủ, dùng một lần rồi đổi cái mới.

**3. Phân quyền.** *Theo vai trò* (RBAC): giảng viên được sửa điểm. *Theo thuộc tính* (ABAC): giảng viên được sửa điểm **của lớp mình dạy**, trong học kỳ này. Luật chung: **mặc định là cấm**.

Với đăng nhập bằng Google hay trường học: dùng OAuth 2 và OpenID Connect. Người dùng nhập mật khẩu ở trang của Google, còn bạn chỉ nhận một tờ giấy đã ký.

:::hoi vi-sao tay
Vì sao so sánh chữ ký phải dùng `hmac.compare_digest` thay vì `==`?
- [ ] Vì `==` không so được hai chuỗi bytes, phải đổi cả hai sang chữ rồi mới so được :: So được.
- [x] `==` dừng ở ký tự sai đầu tiên, đo thời gian trả lời là dò được từng ký tự một :: `compare_digest` luôn tốn thời gian như nhau.
- [ ] Vì nhanh hơn :: Nó chậm hơn một chút, và đó là mục đích.
:::

# 4. Soát một token
> Bốn mẫu bên dưới là bốn kiểu tấn công hoặc lỗi thật.

:::thuat khoa=jwt
## Từng bước kiểm
goi: soat(tk, viec)
nhap: tk = {"alg": "HS256", "ai": "lan", "het_han": 500, "cho": "tro-ly", "ky_dung": True} :: Token đã giải mã base64
nhap: viec = ("xem", "lan") :: Muốn làm gì, với đơn của ai
mau: Sửa thân token | tk={"alg": "HS256", "ai": "admin", "het_han": 500, "cho": "tro-ly", "ky_dung": False}
mau: Đổi thuật toán thành none | tk={"alg": "none", "ai": "admin", "het_han": 500, "cho": "tro-ly", "ky_dung": True}
mau: Token của ứng dụng khác | tk={"alg": "HS256", "ai": "lan", "het_han": 500, "cho": "app-khac", "ky_dung": True}
mau: Xem đơn của người khác | viec=("xem", "nam")
kiem: {"alg", "ai", "het_han", "cho", "ky_dung"} <= set(tk) and len(viec) == 2 :: Token cần đủ năm trường, việc là cặp (hành động, chủ của đơn).
ve: tu tk | sang=[dang] if dang else [] | ten=Token nói gì
ve: bang nk | cot=["hỏi", "trả lời"] | o=(len(nk) - 1, 1) if nk else None | ten=Soát vé, bây giờ là giây 300
---
BAY_GIO = 300
#%%
def soat(tk, viec):
    nk, dang = [], "alg"
    ok = tk["alg"] == "HS256"
    nk.append(["thuật toán có đúng cái mình chọn không", "đúng" if ok else "KHÔNG"])
    if not ok:  #= Thuật toán do MÌNH quy định, không đọc từ token  #: || "{tk['alg']}": token tự khai thuật toán, tin nó là để kẻ xấu chọn cách kiểm. 401. || Đúng HS256.
        return 401
    dang = "ky_dung"
    nk.append(["tính lại chữ ký, có khớp không", "khớp" if tk["ky_dung"] else "KHÔNG"])
    if not tk["ky_dung"]:  #= Chữ ký  #: || Thân đã bị sửa mà không có khóa bí mật để ký lại. 401. || Khớp: thân chưa bị ai sửa. Giờ mới được tin những gì nó nói.
        return 401
    dang = "het_han"
    nk.append(["còn hạn không", "còn" if BAY_GIO < tk["het_han"] else "HẾT"])
    if BAY_GIO >= tk["het_han"]:  #= Hạn dùng  #: || Hết hạn ở giây {tk['het_han']}. 401, đi đổi token mới. || Còn {tk['het_han'] - BAY_GIO} giây.
        return 401
    dang = "cho"
    nk.append(["phát cho mình hay cho ứng dụng khác", tk["cho"]])
    if tk["cho"] != "tro-ly":  #= Nơi nhận  #: || Chữ ký thật, nhưng phát cho "{tk['cho']}". 401. || Đúng là cho mình. Xong phần "bạn là ai": {tk['ai']}.
        return 401
    dang = "ai"
    ok = tk["ai"] == viec[1]
    nk.append([f"{tk['ai']} có được {viec[0]} đơn của {viec[1]}", "được" if ok else "KHÔNG"])
    if not ok:  #= Bây giờ mới tới quyền  #: || 403: biết rõ bạn là ai, và bạn không có quyền với thứ này. || Đơn của chính mình.
        return 403
    dang = None
    return 200  #: 200. Năm câu hỏi, câu nào cũng phải qua.
:::

# 5. Tự code: ký và soát JWT
> Đủ các kiểu tấn công đã từng xảy ra ngoài đời.

:::code jwt
:::

# 6. Trong AI: vì sao SHA-256 không đủ
> Đo tốc độ thử mật khẩu ngay trên máy bạn, rồi nhân lên.

:::chay thu_mat_khau.py
import hashlib
import hmac
import time
def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()
PHO_BIEN = ["123456", "matkhau", "iloveyou", "quynhanh2006", "admin123", "thuyloi", "12345678", "anhyeuem"]
db = {"lan": sha("anhyeuem"), "nam": sha("123456"), "ha": sha("123456"), "my": sha("x9$Kq!vT2m#L")}  #: Database bị lộ, lưu bằng SHA-256 không có muối.
tra = {sha(p): p for p in PHO_BIEN}  #: Bảng tính sẵn: băm một lần, dùng cho mọi database trên đời.
print("rò database SHA-256, tra bảng tính sẵn:", {u: tra.get(h, "chưa ra") for u, h in db.items()})
print("Nam và Hà cùng một bản băm: không có muối nên lộ luôn là trùng mật khẩu\n")
def cham(mk, muoi, vong):  #: PBKDF2 viết tay: băm đi băm lại `vong` lần, cố tình cho chậm.
    u = kq = hmac.digest(mk, muoi + b"\0\0\0\1", "sha256")
    for _ in range(vong - 1):
        u = hmac.digest(mk, u, "sha256")
        kq = bytes(a ^ b for a, b in zip(kq, u))
    return kq
t = time.perf_counter()
for i in range(50000):  #: Đo xem mỗi giây băm được bao nhiêu mật khẩu.
    hashlib.sha256(b"x%d" % i).digest()
nhanh = 50000 / (time.perf_counter() - t)
t = time.perf_counter()
cham(b"x", b"muoi", 2000)
mot = (time.perf_counter() - t) / 2000 * 600_000  #: Đo 2000 vòng rồi suy ra 600 nghìn vòng.
print(f"Python trên máy này: SHA-256 thử được khoảng {nhanh:,.0f} mật khẩu mỗi giây. PBKDF2 600 000 vòng: {mot:.1f} giây cho MỘT mật khẩu (thư viện viết bằng C nhanh hơn nhiều, nhưng tỉ lệ vẫn vậy)")
tong = 26 ** 8  #: Mọi mật khẩu 8 chữ cái thường.
print(f"8 ký tự thường: {tong:,} khả năng. Với card đồ họa 10 tỉ lần mỗi giây: SHA-256 hết {tong / 1e10:.0f} giây; chậm đi 600 000 lần thì hết {tong / 1e10 * 6e5 / 86400:.0f} ngày cho MỖI người")
:::

Người dùng thật chỉ đăng nhập vài lần, chờ 0,2 giây không ai để ý. Kẻ dò mật khẩu cần hàng tỉ lần, và với họ thì thành nhiều tháng.

# 7. Lỗi hay gặp
> Tin dữ liệu do chính người gọi gửi lên.

:::hoi loi-1 tay
API nhận `{"user_id": 7, "cau_hoi": "..."}` và trả lời theo dữ liệu của user 7. Lấy `user_id` từ thân request có vấn đề gì?
- [x] Ai cũng gửi được số 7. Phải lấy từ token đã kiểm chữ ký :: Bất cứ thứ gì trong thân request, header, hay lời của model đều là **lời khai**, không phải bằng chứng.
- [ ] Không sao nếu dùng HTTPS, vì không ai sửa được thân request trên đường đi :: HTTPS bảo vệ đường truyền, không bảo vệ khỏi chính người gửi.
- [ ] Nên đổi thành chuỗi :: Kiểu dữ liệu không liên quan.
:::

:::hoi loi-2
Giải mã JWT không cần khóa. In ra gì?
```
import base64, json
than = base64.urlsafe_b64encode(json.dumps({"mat_khau": "x"}).encode()).decode().rstrip("=")
token = "dau." + than + ".chuky"
p = token.split(".")[1]
print(json.loads(base64.urlsafe_b64decode(p + "=" * (-len(p) % 4))))
```
- [x] {'mat_khau': 'x'} :: Ký không phải là mã hóa. Đừng để gì bí mật trong JWT.
- [ ] Báo lỗi :: Không cần khóa để đọc.
- [ ] {} :: Đọc được nguyên vẹn.
:::

# 8. Bài tập
> Bài cuối là bộ máy phân quyền: vai trò, thuộc tính, và luật cấm thắng luật cho.

:::baitap bam-mat-khau phien-xoay quyen-han
:::

# 9. Kiểm tra
> Nhớ vé xem phim và số ghế.

:::giaithich giai-thich
Từ lúc người dùng gõ mật khẩu tới lúc xem được một đơn hàng, hệ thống kiểm những gì, ở đâu?
- So mật khẩu với bản băm chậm có muối, không bao giờ lưu mật khẩu.
- Phát token có chữ ký, sống ngắn, hoặc phiên lưu ở máy chủ.
- Mỗi request: kiểm thuật toán do mình quy định, chữ ký, hạn, nơi nhận. Sai thì 401.
- Rồi kiểm quyền trên từng đối tượng bằng danh tính lấy từ token, mặc định là cấm. Không có quyền thì 403.
:::

:::hoi kt-1 tay
Nhân viên vừa nghỉ việc. Hệ thống dùng JWT sống 24 giờ. Vấn đề?
- [ ] Không vấn đề, xóa tài khoản trong database là token cũ của người đó cũng hết hiệu lực ngay lúc đó :: JWT không tra lại tài khoản.
- [x] Token cũ vẫn dùng được tới hết ngày. Cho JWT sống vài phút, và refresh token thì kiểm ở máy chủ :: Khi đổi token mới thì phát hiện tài khoản đã khóa.
- [ ] Phải đổi khóa bí mật ngay :: Được, nhưng mọi người khác cũng bị đuổi ra.
:::
