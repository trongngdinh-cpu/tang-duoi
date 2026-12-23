---
title: Kiến trúc phần mềm
phase: 2
order: 13
summary: Chia app thành từng tầng, mũi tên phụ thuộc chỉ đi một chiều. Và vì sao monolith thường là lựa chọn đúng.
pattern: lõi không biết gì về bên ngoài
needs: [solid, sql, he-phan-tan]
mainTask: lop-nghiep-vu
lab:
  id: kien-truc
  title: Một yêu cầu đi qua các tầng
  text: Đặt mua một món, xem từng tầng làm gì và tầng nào được biết tầng nào.
sources:
  - "Cosmic Python | https://www.cosmicpython.com/book/preface.html | Sách miễn phí về kiến trúc cho app Python, có repository và service layer"
  - "MonolithFirst | https://martinfowler.com/bliki/MonolithFirst.html | Vì sao nên bắt đầu bằng một khối"
---

# 1. Quy tắc giảm giá nằm ở đâu
> "Đơn trên 200 nghìn thì miễn phí ship."

:::hoi doan-1 tay
Bạn tìm trong code và thấy con số 200 nằm ở ba nơi: file giao diện, hàm API, và một câu SQL. Chuyện gì sẽ xảy ra khi đổi thành 300?
- [ ] Sửa một chỗ là xong, vì cả ba nơi cùng nói về một con số nên chương trình tự hiểu :: Có ba chỗ.
- [x] Sẽ có người sửa sót, và giao diện báo miễn phí nhưng hóa đơn vẫn tính tiền :: Quy tắc nghiệp vụ phải có **một nhà**. Kiến trúc trả lời câu hỏi: nhà đó ở đâu.
- [ ] Không ảnh hưởng gì :: Đây là lỗi mất tiền thật.
:::

:::hoi nhac-1 tay
Nhắc bài SOLID. Vì sao phần chính của app không nên import thẳng thư viện của một nhà cung cấp LLM?
- [ ] Vì import thư viện ngoài làm chương trình khởi động chậm hơn :: Không đáng kể.
- [x] Vì đổi nhà cung cấp hoặc viết test sẽ phải sửa phần chính :: Hôm nay áp dụng đúng ý đó cho cả database và giao diện web.
- [ ] Vì thư viện đó không miễn phí :: Không liên quan.
:::

# 2. Nhà hàng có ba khu
> Phục vụ, bếp, kho.

Phục vụ nói chuyện với khách, không nấu. Bếp biết công thức, không biết khách ngồi bàn nào. Kho giữ nguyên liệu, không biết hôm nay nấu món gì.

- **Tầng giao tiếp:** nhận HTTP, kiểm tra dữ liệu vào, đổi kết quả thành JSON.
- **Tầng nghiệp vụ:** các quy tắc của bài toán. Miễn phí ship từ bao nhiêu, hết hàng thì sao. Không có chữ HTTP hay SQL nào ở đây.
- **Tầng dữ liệu:** đọc ghi database, gọi API ngoài.

Phục vụ đình công thì bếp vẫn nấu được cho đơn đặt qua điện thoại. Tức là đổi web thành app di động hay dòng lệnh, tầng nghiệp vụ giữ nguyên.

# 3. Mũi tên chỉ vào trong
> Clean architecture chỉ có đúng một luật.

## Vì sao không để chung một file

Một file 2 000 dòng vẫn chạy. Vấn đề nằm ở lúc **sửa**. Khi việc đọc HTTP, tính tiền và viết SQL nằm lẫn trong một hàm, đổi một thứ là phải hiểu cả ba. Kiến trúc là câu trả lời cho: *muốn đổi X thì phải mở những file nào?* Câu trả lời tốt là "một".

Hai từ dùng để đo:
- **Gắn kết** (*cohesion*): những thứ nằm cùng một chỗ có thật sự liên quan nhau không. Càng cao càng tốt.
- **Phụ thuộc** (*coupling*): đổi chỗ này có làm hỏng chỗ kia không. Càng thấp càng tốt.

:::chay ba_tang.py
class KhoTrongBoNho:  #: **Tầng dữ liệu.** Chỉ biết cất và lấy. Bản thật dùng PostgreSQL, bản này dùng dict.
    def __init__(self): self.don = {}
    def luu(self, ma, don): self.don[ma] = don
class DatHang:  #: **Tầng nghiệp vụ.** Chứa luật của bài toán. Không có chữ SQL, không có chữ HTTP.
    MIEN_SHIP_TU = 200
    def __init__(self, kho): self.kho = kho  #: Nhận kho từ ngoài, không tự tạo.
    def dat(self, ma, tien):
        if tien <= 0: raise ValueError("tiền phải dương")
        ship = 0 if tien >= self.MIEN_SHIP_TU else 30  #: Luật "miễn phí ship" nằm đúng một chỗ.
        self.kho.luu(ma, tien + ship)
        return tien + ship
def nhan_request(app, body):  #: **Tầng giao tiếp.** Đổi dữ liệu từ ngoài vào, đổi kết quả và lỗi thành mã HTTP.
    try:
        return 200, {"tong": app.dat(body["ma"], int(body["tien"]))}
    except (KeyError, ValueError) as e:
        return 400, {"loi": str(e)}
app = DatHang(KhoTrongBoNho())  #: Ghép các tầng lại ở **một** nơi duy nhất, ngoài cùng.
print(nhan_request(app, {"ma": "d1", "tien": "150"}))
print(nhan_request(app, {"ma": "d2", "tien": "-5"}))
:::


> **Phần bên trong không được biết tên của phần bên ngoài.**

Nghiệp vụ ở giữa. Web, database, LLM ở vòng ngoài. Vòng ngoài import vòng trong, không bao giờ ngược lại.

Nhưng nghiệp vụ cần đọc dữ liệu thì sao? Nó khai báo một lời hứa: "tôi cần thứ gì đó có `tim(ma)` và `luu(don)`". Tầng dữ liệu viết class thỏa lời hứa đó rồi truyền vào. Chạy thật thì truyền bản dùng PostgreSQL, chạy test thì truyền bản dùng dict.

**Monolith hay microservices?** Monolith là một chương trình duy nhất, bên trong chia tầng gọn gàng. Microservices là chia thành nhiều chương trình gọi nhau qua mạng, và bạn nhận về mọi vấn đề của bài Hệ phân tán. Nhóm dưới vài chục người thì monolith gần như luôn đúng.

:::hoi vi-sao tay
Nhóm 3 người chia app thành 8 microservice. Hậu quả hay gặp nhất?
- [ ] App chạy nhanh hơn, vì tám chương trình nhỏ cùng làm việc thay cho một chương trình lớn :: Mỗi lời gọi hàm giờ là một lời gọi mạng, chậm hơn hàng nghìn lần.
- [x] Dành phần lớn thời gian cho việc triển khai, theo dõi, và lỗi giữa các service :: Microservices giải quyết vấn đề của **tổ chức đông người**, không phải vấn đề của code.
- [ ] Không có hậu quả gì :: Đây là lý do nhiều startup phải gộp lại.
:::

# 4. Theo dõi một yêu cầu
> Để ý tầng nào đang nói, và nó không nhắc tới cái gì.

:::thuat
## Đặt mua
goi: api_dat_mua(kho, yeu_cau)
nhap: kho = {"tra": [30, 5], "banh": [120, 1]} :: Kho: tên → [giá, số lượng]
nhap: yeu_cau = {"mon": "tra", "sl": "2"} :: Yêu cầu từ web
mau: Miễn phí ship | yeu_cau={"mon": "banh", "sl": "1"} | kho={"banh": [250, 3]}
mau: Hết hàng | yeu_cau={"mon": "banh", "sl": "4"}
mau: Dữ liệu sai | yeu_cau={"mon": "tra", "sl": "hai"}
mau: Không có món | yeu_cau={"mon": "pho", "sl": "1"}
kiem: 1 <= len(kho) <= 5 :: Tối đa 5 món.
ve: thu [{"role": a, "content": b} for a, b in nk] | ten=Các tầng nói chuyện với nhau
ve: tu {k: f"giá {v[0]}, còn {v[1]}" for k, v in kho.items()} | ten=Tầng dữ liệu đang giữ
---
nk = []
class HetHang(Exception): pass

def tim_mon(kho, ten):
    nk.append(("dữ liệu", f"đọc món {ten}"))  #: Tầng dữ liệu tìm món {ten}. Nó không biết ai hỏi và hỏi để làm gì.
    return kho.get(ten)

def tru_kho(kho, ten, sl):
    kho[ten][1] -= sl
    nk.append(("dữ liệu", f"ghi số lượng mới: {kho[ten][1]}"))  #: Tầng dữ liệu ghi số lượng mới.

def dat_mua(kho, ten, sl):
    mon = tim_mon(kho, ten)
    if mon is None:
        raise LookupError(ten)
    if mon[1] < sl:  #: Tầng nghiệp vụ: cần {sl}, còn {mon[1]}. || Không đủ. || Đủ.
        raise HetHang(ten)
    tien = mon[0] * sl
    ship = 0 if tien >= 200 else 20
    nk.append(("nghiệp vụ", f"{sl} × {mon[0]} = {tien}, ship {ship}"))  #: Tầng nghiệp vụ tính tiền. Quy tắc 200 chỉ nằm ở đúng chỗ này.
    tru_kho(kho, ten, sl)
    return tien + ship

def api_dat_mua(kho, yeu_cau):
    nk.append(("web", f"nhận {yeu_cau}"))  #: Tầng web nhận yêu cầu, mọi thứ còn là chữ.
    try:
        sl = int(yeu_cau["sl"])
        tong = dat_mua(kho, yeu_cau["mon"], sl)
        kq = (200, {"tong": tong})
    except ValueError:
        kq = (400, {"loi": "số lượng phải là số"})
    except LookupError:
        kq = (404, {"loi": "không có món này"})
    except HetHang:
        kq = (409, {"loi": "hết hàng"})
    nk.append(("web", f"trả về {kq[0]} {kq[1]}"))  #: Tầng web đổi kết quả hoặc lỗi thành mã HTTP {kq[0]}. Chỉ tầng này biết có HTTP.
    return kq
:::

Tầng nghiệp vụ ném `HetHang`, không ném "lỗi 409". Đổi lỗi thành mã HTTP là việc của tầng web.

# 5. Tự code: tầng nghiệp vụ
> Bài chấm sẽ truyền vào kho giả và đồng hồ giả.

:::code lop-nghiep-vu
:::

# 6. Trong AI: app RAG nhìn từ trên cao
> Mỗi ô thay được mà không đụng tới ô khác.

:::chay rag_kien_truc.py
from dataclasses import dataclass
@dataclass
class TroLyTaiLieu:  #: Phần **nghiệp vụ**, chỉ biết hai lời hứa chứ không biết tên hãng nào.
    tim: object  #: Thứ có `tim(cau, k)`, trả về list đoạn.
    llm: object  #: Thứ có `hoi(prompt)`, trả về chữ.
    it_nhat: float = 0.5  #: Điểm thấp hơn mức này thì coi như không liên quan.
    def tra_loi(self, cau):
        doan = [d for d in self.tim.tim(cau, 3) if d["diem"] >= self.it_nhat]  #: Tìm 3 đoạn, bỏ những đoạn điểm thấp.
        if not doan:  #: Không có gì thì **nói thẳng là không có**, không đưa cho LLM đoán bừa.
            return {"tra_loi": "Tôi không tìm thấy trong tài liệu.", "nguon": []}
        prompt = "\n".join(d["chu"] for d in doan) + f"\n\nCâu hỏi: {cau}"  #: Ghép các đoạn và câu hỏi thành một prompt.
        return {"tra_loi": self.llm.hoi(prompt), "nguon": [d["ten"] for d in doan]}  #: Trả lời kèm nguồn, để người dùng kiểm lại được.
class TimGia:  #: Bộ tìm kiếm giả: luôn trả về hai đoạn, một đoạn tốt, một đoạn lạc đề.
    def tim(self, cau, k):
        return [
            {"ten": "nội quy", "chu": "Nghỉ 12 ngày mỗi năm.", "diem": 0.9},
            {"ten": "menu", "chu": "Phở 50k", "diem": 0.1},
        ]
class LLMGia:
    def hoi(self, p):
        return "12 ngày" if "12 ngày" in p else "không rõ"
print(TroLyTaiLieu(TimGia(), LLMGia()).tra_loi("được nghỉ mấy ngày?"))
print(TroLyTaiLieu(TimGia(), LLMGia(), it_nhat=0.95).tra_loi("được nghỉ mấy ngày?"))  #: Nâng ngưỡng lên 0.95 thì không đoạn nào đủ điểm, và trợ lý biết từ chối.
:::

Quy tắc "không tìm thấy thì nói không tìm thấy" là nghiệp vụ, nằm ở giữa. Đổi vector database, đổi model đều là chuyện của vòng ngoài. Bạn sẽ dựng đúng khung này ở Phase 10.

# 7. Lỗi hay gặp
> Tầng có tên đẹp nhưng mũi tên đi lung tung.

:::hoi loi-1 tay
Hàm nghiệp vụ trả về `JSONResponse(status_code=404)`. Sai ở đâu?
- [ ] Mã 404 không đúng :: Mã đúng hay không chưa phải vấn đề.
- [x] Nghiệp vụ đang biết về HTTP :: Gọi hàm đó từ dòng lệnh hay từ một job nền thì nhận về một thứ vô nghĩa. Hãy ném lỗi của riêng bài toán, để tầng web đổi thành mã.
- [ ] Phải trả về dict :: Kiểu trả về không phải là gốc của vấn đề.
:::

:::hoi loi-2 tay
"Để cho gọn", mọi thứ dùng chung nằm trong `utils.py`, giờ dài 3 000 dòng và file nào cũng import. Hậu quả?
- [ ] Python chạy chậm đi thấy rõ, vì mỗi lần gọi một hàm nhỏ lại phải đọc cả file 3 000 dòng đó vào :: Không đáng kể.
- [x] Mọi phần của app dính vào nhau qua file đó, sửa một hàm không biết ảnh hưởng tới đâu :: Đặt hàm ở nơi nó được dùng. Chỉ đưa ra chỗ chung khi có ít nhất hai nơi thật sự cần.
- [ ] Không có hậu quả :: Đây là triệu chứng quen thuộc của kiến trúc không có chủ.
:::

# 8. Bài tập
> Mỗi bài là một mảnh hay gặp khi dựng app thật.

:::baitap kiem-tra-mui-ten doi-loi-thanh-ma hang-doi-su-kien
:::

# 9. Kiểm tra
> Vẽ ba vòng tròn lồng nhau.

:::giaithich giai-thich
Vì sao tầng nghiệp vụ không nên biết gì về web và database?
- Quy tắc của bài toán thay đổi vì lý do khác với việc đổi web framework hay đổi database.
- Tách ra thì dùng lại được cho web, dòng lệnh, job nền.
- Test được rất nhanh bằng kho giả, không cần dựng database.
- Mỗi quy tắc chỉ nằm ở một chỗ, đổi một lần là đổi hết.
:::

:::hoi kt-1 tay
Câu nào đúng về monolith?
- [ ] Là code viết dồn vào một file lớn, không chia hàm, không chia lớp, không ai dám sửa :: Đó là code bừa. Monolith vẫn chia tầng rõ ràng được.
- [x] Là một chương trình được triển khai một lần, bên trong vẫn chia phần rõ ràng :: Khi thật sự cần, tách một phần ra thành service riêng sẽ dễ vì ranh giới đã có sẵn.
- [ ] Luôn kém microservices :: Với đa số nhóm thì ngược lại.
:::
