---
title: FastAPI từ bên trong
phase: 12
order: 1
summary: Bạn viết một hàm Python có type hint, và nó thành một API biết kiểm đầu vào, tự có tài liệu. Tự viết bản nhỏ để biết phép màu nằm ở đâu.
pattern: chữ ký hàm chính là hợp đồng của API
needs: [mang-http, type-hints, asyncio, dau-ra-json]
mainTask: mini-fastapi
lab:
  id: fastapi
  title: Một request đi qua các tầng
  text: Tìm đường, kiểm khóa, kiểm kiểu, chạy hàm. Hỏng ở tầng nào thì dừng ở tầng đó.
sources:
  - "FastAPI, First Steps | https://fastapi.tiangolo.com/tutorial/first-steps/ | Tài liệu chính thức, đọc theo thứ tự"
  - "ASGI specification | https://asgi.readthedocs.io/en/latest/specs/www.html | Giao kèo giữa máy chủ và ứng dụng Python"
---

# 1. Quầy lễ tân
> Bạn không đi thẳng vào phòng giám đốc. Lễ tân hỏi: gặp ai, có hẹn chưa, giấy tờ đâu.

:::hoi doan-1 tay
Hàm `don(id: int)` được gọi từ địa chỉ `/don/abc`. Ai nên phát hiện "abc" không phải số?
- [ ] Hàm `don`, bằng một câu if ở dòng đầu :: Rồi 50 hàm viết 50 câu if, có cái quên.
- [x] Tầng ở trước hàm, dựa vào chính chữ `int` bạn đã viết :: Hàm chỉ chạy khi đầu vào đã sạch. Đó là ý tưởng chính của FastAPI.
- [ ] Database, khi tra mã đơn "abc" mà không ra dòng nào :: Muộn quá, và thông báo lỗi sẽ rất khó hiểu.
:::

:::hoi nhac-1 tay
Nhắc bài HTTP. Mã 422 khác 500 thế nào?
- [x] 422 là lỗi của người gọi, gửi dữ liệu sai. 500 là lỗi của mình :: Trả 500 cho đầu vào sai thì người gọi sẽ thử lại mãi, và bạn bị gọi dậy lúc nửa đêm.
- [ ] Giống nhau, đều là lỗi :: Người nhận phải làm hai việc khác nhau.
- [ ] 422 là lỗi nặng hơn 500, vì máy chủ còn không hiểu nổi yêu cầu :: Không có nặng nhẹ, chỉ có lỗi của ai.
:::

# 2. Phòng khám có quy trình
> Lấy số, đo huyết áp, gặp bác sĩ, lấy thuốc. Bác sĩ không phải tự đo huyết áp.

Một API có hàng chục hàm, hàm nào cũng cần: kiểm đầu vào, kiểm người gọi, mở kết nối database rồi nhớ đóng, ghi log, đổi kết quả thành JSON. Viết lặp lại thì dài và sẽ có chỗ quên. Framework gom những việc đó ra ngoài, để hàm của bạn chỉ còn **việc chính**.

# 3. Bốn thứ bên trong
> Không có thứ nào mới. Bạn đã học đủ để tự viết.

## Backend là gì

Trang web chạy trên máy của khách. **Backend** là chương trình chạy trên máy của bạn, nhận request từ khắp nơi, kiểm tra, làm việc, rồi trả lời. Khóa API của LLM phải nằm ở đây, vì mọi thứ gửi xuống trình duyệt thì khách đều đọc được.

Một **endpoint** là một địa chỉ cộng một phương thức: `POST /hoi`, `GET /don/17`. Mỗi endpoint ứng với một hàm Python.

Bản nhỏ nhất, chạy bằng `uvicorn main:app`:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/don/{id}")            # {id} trong đường dẫn thành tham số id
def xem_don(id: int, dai: bool = False):    # int: "abc" bị từ chối với mã 422, hàm không hề chạy
    return {"id": id, "dai": dai}           # dict tự thành JSON
```

Gọi `/don/17?dai=true`: `id` lấy từ đường dẫn, `dai` không có trong đường dẫn nên lấy từ phần sau dấu `?`. Mở `/docs` thì có sẵn trang tài liệu bấm thử được, sinh ra từ chính type hint.


**1. Tìm đường (*router*).** Danh sách mẫu như `/don/{id}`, thử lần lượt từ trên xuống. Mẫu nào khớp **trước** thì thắng.

**2. Đọc chữ ký hàm.** `inspect.signature` cho biết tên, kiểu, mặc định của từng tham số. Tên có trong đường dẫn thì lấy ở đường dẫn, kiểu là một model Pydantic thì lấy ở thân request, còn lại lấy ở phần sau dấu `?`.

**3. Phụ thuộc (*dependency injection*).** Tham số `db = Depends(mo_db)` nghĩa là: trước khi gọi tôi, hãy gọi `mo_db` rồi đưa kết quả vào đây. Khi test thì thay `mo_db` bằng hàm giả, không sửa một dòng code nào.

**4. ASGI.** Máy chủ như Uvicorn lo mạng, ứng dụng lo logic. Hai bên nói chuyện qua một hàm duy nhất:

```
async def app(scope, receive, send): ...
```

`scope` là đường dẫn và header, `receive()` lấy từng khúc thân request, `send()` gửi từng khúc trả lời. Nhờ gửi **từng khúc** nên mới stream được chữ của LLM.

**`async def` hay `def`?** Hàm gọi LLM, database bằng thư viện async thì dùng `async def`. Hàm dùng thư viện thường, hoặc tính toán nặng, thì dùng `def`: FastAPI chạy nó ở luồng khác. Sai lầm nặng nhất là `async def` mà bên trong gọi `time.sleep` hay `requests.get`: **cả máy chủ đứng lại**, không chỉ khách đó.

:::hoi vi-sao tay
Vì sao FastAPI biết tự vẽ ra trang tài liệu `/docs`?
- [ ] Nó đọc các dòng comment và docstring bạn viết ở đầu mỗi hàm, rồi ghép tất cả lại thành trang :: Docstring chỉ là phần mô tả thêm.
- [x] Chữ ký hàm đã nói đủ: đường nào, tham số nào, kiểu gì. Nó xuất ra JSON theo chuẩn OpenAPI :: Một nguồn duy nhất cho việc kiểm đầu vào và viết tài liệu nên hai thứ không bao giờ lệch nhau.
- [ ] Có người viết sẵn :: Không ai viết cho API của bạn.
:::

# 4. Đi qua từng tầng
> Mẫu thứ ba là lỗi ai cũng gặp một lần.

:::thuat
## Một request
goi: phuc_vu(duong, khoa)
nhap: duong = "/don/7" :: Đường dẫn
nhap: khoa = "k-lan" :: Khóa của người gọi
mau: Không phải số | duong="/don/bay"
mau: Không có khóa | khoa=""
mau: Đường khai báo sau bị che | duong="/don/moi-nhat"
mau: Không có đường này | duong="/xyz"
kiem: duong.startswith("/") and len(duong) <= 30 :: Đường dẫn bắt đầu bằng dấu /.
ve: bang [[m, h] for m, h in DUONG] | cot=["mẫu đường", "hàm"] | tu=[(k, 0), (k, 1)] if k is not None else [] | ten=Bảng đường, thử từ trên xuống
ve: bang nk | cot=["tầng", "kết quả"] | o=(len(nk) - 1, 1) if nk else None | ten=Đi tới đâu rồi
ve: tu {"tham số": ts, "trả lời": tl} | ten=Kết quả
---
DUONG = [("/", "trang_chu"), ("/don/{id}", "mot_don"), ("/don/moi-nhat", "don_moi_nhat")]
KHACH = {"k-lan": "Lan"}
def khop(mau, duong):
    a, b = mau.split("/"), duong.split("/")
    if len(a) != len(b) or any(x != y and not x.startswith("{") for x, y in zip(a, b)): return None
    return {x[1:-1]: y for x, y in zip(a, b) if x.startswith("{")}
#%%
def phuc_vu(duong, khoa):
    nk, tl, ts, k = [], "", None, None
    for k in range(len(DUONG)):  #= Thử từng mẫu đường
        ts = khop(DUONG[k][0], duong)
        if ts is not None:  #= Mẫu này có khớp không  #: So "{DUONG[k][0]}" với "{duong}". || Khớp: gọi hàm {DUONG[k][1]}. Không thử tiếp nữa. || Không khớp, thử mẫu sau.
            break
    if ts is None:
        k = None
        nk.append(["tìm đường", "không có"])
        tl = "404"
        return tl  #= Hết danh sách mà không khớp  #: 404: không có đường này.
    nk.append(["tìm đường", DUONG[k][1]])
    khach = KHACH.get(khoa)
    nk.append(["kiểm khóa", khach or "không hợp lệ"])
    if khach is None:  #= Người gọi là ai  #: || 401: chưa biết bạn là ai. Hàm chưa hề chạy. || Đây là {khach}.
        tl = "401"
        return tl
    for ten in list(ts):
        ok = ts[ten].isdigit()
        nk.append([f"kiểm {ten}: int", "ổn" if ok else "sai kiểu"])
        if not ok:  #= Đổi chữ thành số theo type hint  #: || 422: "{ts[ten]}" không phải số nguyên.{' Bạn muốn gọi don_moi_nhat, nhưng mẫu có ngoặc nhọn đứng trước đã giành mất.' if duong == '/don/moi-nhat' else ''} || "{ts[ten]}" đổi được thành số.
            tl = "422"
            return tl
        ts[ten] = int(ts[ten])
    nk.append(["chạy hàm", DUONG[k][1]])
    tl = "200"
    return tl  #= Giờ hàm của bạn mới chạy  #: Gọi {DUONG[k][1]}({', '.join(f'{a}={b}' for a, b in ts.items())}). Mọi thứ đã được kiểm.
:::

# 5. Tự code: FastAPI trong 60 dòng
> Đọc chữ ký hàm, lấy tham số đúng chỗ, báo lỗi đúng mã.

:::code mini-fastapi
:::

# 6. Trong AI: FastAPI thật, có stream
> Chạy ngay trong trang, không cần máy chủ: httpx nói thẳng ASGI với ứng dụng.

:::chay fastapi_that.py
import asyncio
import httpx
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
app = FastAPI()
class Hoi(BaseModel):  #: Hình dạng của thân request. Sai luật thì trả 422, hàm không chạy.
    cau: str = Field(min_length=1, max_length=200)
    nhiet_do: float = Field(0.0, ge=0, le=2)
async def khach(x_khoa: str = Header("")):  #: Một **phụ thuộc**: kiểm khóa trong header `X-Khoa`, trả về tên khách.
    if x_khoa != "k-lan":
        raise HTTPException(401, "khóa không hợp lệ")
    return "Lan"
async def goi_model():  #: Phụ thuộc thứ hai: đưa ra hàm gọi LLM.
    async def that(cau):
        raise RuntimeError("test mà gọi API thật")
    return that
@app.post("/hoi")
async def hoi(h: Hoi, ai: str = Depends(khach), model=Depends(goi_model)):  #: `Depends` nghĩa là: chạy hàm kia trước, rồi đưa kết quả vào đây.
    async def chay():
        async for tu in model(h.cau):
            yield f"data: {tu}\n\n"  #: Mỗi từ là một sự kiện SSE, gửi đi ngay.
    return StreamingResponse(chay(), media_type="text/event-stream")
async def gia(cau):  #: Model giả để test.
    for t in ("Chào", "bạn", "nhé"):
        yield t
async def tra_gia():
    return gia
app.dependency_overrides[goi_model] = tra_gia  #: Thay model thật bằng model giả, không sửa một dòng nào trong hàm `hoi`.
async def main():
    noi = httpx.ASGITransport(app=app)  #: Nói chuyện thẳng với ứng dụng trong bộ nhớ, không cần mở cổng mạng.
    async with httpx.AsyncClient(transport=noi, base_url="http://t") as c:
        khoa = {"X-Khoa": "k-lan"}
        r = await c.post("/hoi", json={"cau": "hi"})
        print("thiếu khóa  ", r.status_code, r.json()["detail"])
        r = await c.post("/hoi", json={"cau": "hi", "nhiet_do": 9}, headers=khoa)
        print("nhiệt độ 9  ", r.status_code, r.json()["detail"][0]["msg"])
        r = await c.post("/hoi", json={"cau": "hi"}, headers=khoa)
        print("ổn          ", r.status_code, r.text.split("\n\n"))
        d = (await c.get("/openapi.json")).json()  #: Tài liệu tự sinh. Ràng buộc `ge=0, le=2` hiện luôn trong đó.
        o = d["components"]["schemas"]["Hoi"]["properties"]["nhiet_do"]
        print("tài liệu tự sinh:", list(d["paths"]), "| nhiet_do từ", o["minimum"], "tới", o["maximum"])
asyncio.run(main())
:::

Một dòng `ge=0, le=2` vừa chặn đầu vào sai, vừa hiện trong tài liệu. Và model thật được thay bằng model giả mà hàm `hoi` không hay biết.

# 7. Lỗi hay gặp
> Hai lỗi chỉ lộ ra khi có nhiều người dùng.

:::hoi loi-1 tay
`async def tom_tat(): return requests.post(LLM_URL, ...).json()` mất 10 giây. Một người chờ 10 giây. Người thứ hai vào cùng lúc thì sao?
- [ ] Cũng chờ đúng 10 giây, vì hàm `async` thì mọi người chạy cùng lúc, không ai phải đợi ai :: Chỉ khi bên trong có `await`.
- [x] Phải chờ người thứ nhất xong rồi mới bắt đầu: 20 giây. Cả trang chủ cũng đứng :: `requests` giữ chặt vòng lặp sự kiện. Dùng `httpx.AsyncClient`, hoặc bỏ chữ `async` đi.
- [ ] Báo lỗi 503 :: Không có gì báo lỗi, chỉ thấy chậm. Vì thế mới khó tìm.
:::

:::hoi loi-2
Biến toàn cục trong máy chủ. In ra gì?
```
lich_su = []
def hoi(khach, cau):
    lich_su.append(cau)
    return len(lich_su)
hoi("Lan", "mật khẩu của tôi là...")
print(hoi("Nam", "chào"))
```
- [x] 2 :: Lịch sử của Nam có câu của Lan. Dữ liệu của từng người phải nằm ở nơi có khóa theo người, không nằm ở biến chung.
- [ ] 1 :: List này dùng chung cho mọi khách.
- [ ] Báo lỗi :: Chạy êm, và rò dữ liệu.
:::

# 8. Bài tập
> Ba mảnh còn lại của framework: lớp giữa, phụ thuộc, và giao kèo với máy chủ. Thêm một bài viết API bằng FastAPI thật.

:::baitap lop-giua tiem-phu-thuoc tv-fastapi asgi
:::

# 9. Kiểm tra
> Nhớ quầy lễ tân.

:::giaithich giai-thich
Từ lúc request tới cho đến khi hàm của bạn chạy, FastAPI làm những gì? Nó biết phải làm vậy nhờ đâu?
- So đường dẫn với các mẫu theo thứ tự khai báo, mẫu khớp trước thì thắng.
- Đọc chữ ký hàm để biết tham số lấy từ đường dẫn, từ query hay từ thân request, và kiểu gì.
- Đổi kiểu và kiểm ràng buộc, sai thì trả 422, hàm không chạy.
- Gọi các phụ thuộc trước, đưa kết quả vào hàm, và khi test thì thay được bằng bản giả.
:::

:::hoi kt-1 tay
Hàm xử lý chỉ đọc file PDF 200 trang rồi trả chữ, mất 8 giây tính toán bằng CPU. Khai báo thế nào?
- [ ] `async def`, vì hàm async thì việc nặng tới đâu cũng không làm máy chủ phải đứng chờ :: 8 giây đó cả máy chủ đứng im.
- [x] Đừng làm trong request: nhận file, trả mã việc ngay, để một tiến trình khác đọc :: `def` thường thì đỡ hơn `async def`, nhưng 8 giây CPU vẫn tranh GIL. Bài Hàng đợi nói về cách này.
- [ ] Tăng thời gian chờ lên :: Người dùng thì không tăng kiên nhẫn được.
:::
