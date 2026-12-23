---
title: Đầu ra có cấu trúc
phase: 8
order: 3
summary: Code cần dữ liệu, không cần văn xuôi. Schema, kiểm tra, và vòng lặp đưa lỗi cho model tự sửa.
pattern: khai báo hình dạng, kiểm tra, sai thì trả lại kèm lý do
needs: [prompt, type-hints]
mainTask: lay-json
lab:
  id: dau-ra-json
  title: Vòng lặp tự sửa
  text: Model trả JSON hỏng, bộ kiểm tra nói sai ở đâu, model sửa lại.
videos:
  - "yj-wSRJwrrc | Pydantic is all you need: Jason Liu | AI Engineer | Cả video | Vì sao nên coi đầu ra của LLM là một kiểu dữ liệu. | Khi JSON sai kiểu, gửi lại gì cho model thì nó sửa được?"
sources:
  - "OpenAI, Structured Outputs | https://developers.openai.com/api/docs/guides/structured-outputs | Ép đầu ra theo JSON Schema"
  - "Pydantic | https://docs.pydantic.dev/latest/concepts/models/ | Khai báo và kiểm tra dữ liệu"
  - "JSON Schema | https://json-schema.org/understanding-json-schema/ | Ngôn ngữ mô tả hình dạng JSON"
---

# 1. "Dạ, đây là JSON bạn cần"
> Bạn bảo: chỉ trả về JSON. Nó trả về JSON, kèm một lời chào.

:::hoi doan-1
In ra gì?
```
import json
tra_loi = 'Đây là kết quả:\n```json\n{"tuoi": 20}\n```'
try:
    print(json.loads(tra_loi)["tuoi"])
except json.JSONDecodeError:
    print("hỏng")
```
- [ ] 20 :: `json.loads` đòi **cả chuỗi** phải là JSON.
- [x] hỏng :: Lời chào và dấu ``` đều làm hỏng. Người đọc thì hiểu, máy thì không.
- [ ] None :: Nó báo lỗi chứ không trả về None.
:::

:::hoi nhac-1 tay
Nhắc bài Type hints. Vì sao `def f(x: int)` không đảm bảo x là số nguyên lúc chạy?
- [x] Python không kiểm tra type hint khi chạy :: Pydantic thì có. Nó đọc chính các type hint đó và kiểm tra dữ liệu thật.
- [ ] Vì `int` của Python có thể lớn tùy ý nên không kiểm tra được :: Không liên quan.
- [ ] Vì phải viết `x = int` :: Đó là giá trị mặc định.
:::

# 2. Tờ khai có ô sẵn
> Phát giấy trắng thì mỗi người viết một kiểu. Phát tờ khai có ô thì ai cũng điền giống nhau.

Cô văn thư không tự đoán giúp bạn. Thiếu ngày sinh thì trả lại, **chỉ rõ ô nào thiếu**. Bạn sửa ô đó rồi nộp lại.

Schema là tờ khai. Bộ kiểm tra là cô văn thư. Model là người điền.

# 3. Ba mức đảm bảo
> Từ "xin đấy" tới "không thể khác được".

## Vấn đề

Chương trình của bạn cần `so_tien` để cộng vào sổ. Model trả về:

> Dạ, dựa trên hóa đơn thì tổng số tiền là khoảng **1,2 triệu** ạ!

Người đọc hiểu, code thì không. Bạn cần một **object JSON** có đúng tên trường, đúng kiểu, lần nào cũng vậy.

**Schema** là bản mô tả hình dạng của JSON: có những trường nào, kiểu gì, trường nào bắt buộc, giá trị được phép nằm trong khoảng nào.

:::chay json_hong_kieu_gi.py
import json
kieu = {  #: Bốn cách hỏng hay gặp nhất, model lớn hay nhỏ đều từng mắc.
    "kèm lời dẫn": 'Đây là kết quả: {"tien": 5}',
    "bọc trong markdown": '```json\n{"tien": 5}\n```',
    "phẩy thừa ở cuối": '{"tien": 5,}',
    "bị cắt ngang": '{"tien": 5, "mon": ["phở", "tr',
}
for ten, chu in kieu.items():
    try:
        json.loads(chu)
    except json.JSONDecodeError as e:
        giua = chu[chu.find("{"):chu.rfind("}") + 1]  #: Mẹo đơn giản: chỉ lấy từ dấu `{` đầu tiên tới dấu `}` cuối cùng.
        try:
            print(f"{ten:20} hỏng, cắt ra thì được: {json.loads(giua)}")
        except json.JSONDecodeError:
            print(f"{ten:20} hỏng hẳn: {e.msg}")  #: Hai kiểu sau thì không cứu được bằng cách cắt, phải bảo model viết lại.
:::


**Mức 1, dặn trong prompt.** Model nhỏ hay quên, model lớn thỉnh thoảng quên.

**Mức 2, dặn, kiểm tra, sửa.** Khai báo bằng Pydantic:

```python
from pydantic import BaseModel, Field

class HoaDon(BaseModel):
    so_tien: float = Field(gt=0, description="tổng cộng, tính bằng đồng")
    ngay: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$")
    mon: list[str]
```

`HoaDon.model_json_schema()` cho ra schema để đưa vào prompt. `HoaDon.model_validate_json(chu)` kiểm tra. Sai thì gửi lại **thông báo lỗi** cho model.

**Mức 3, ép lúc sinh chữ** (*constrained decoding*). Ở mỗi token, máy chủ đặt xác suất bằng 0 cho mọi token làm hỏng schema. Sau `{"tuoi": ` thì chỉ chữ số được phép. JSON **luôn** đúng hình dạng. Các API gọi là *structured outputs*:

```python
r = client.responses.parse(model=..., input=[...], text_format=HoaDon)
hoa_don = r.output_parsed        # đã là một object HoaDon
```

**Đúng hình dạng không có nghĩa là đúng sự thật.** Schema đảm bảo `so_tien` là số dương. Nó không đảm bảo đó là số trong hóa đơn.

:::hoi vi-sao tay
Trong schema, vì sao nên đặt trường `ly_do` **trước** trường `ket_luan`?
- [ ] Để đẹp mắt :: Máy không quan tâm đẹp.
- [x] Model sinh từ trái sang phải: viết lý do trước thì kết luận được dựa trên lý do :: Đặt ngược lại thì nó kết luận vội rồi bịa lý do cho khớp.
- [ ] JSON bắt buộc các trường phải xếp theo thứ tự chữ cái, nên `ly_do` phải đứng sau `ket_luan` :: Không có luật đó.
:::

# 4. Hỏng, chỉ lỗi, sửa
> Ba lần trả lời của một model hay quên.

:::thuat khoa=lay-json
## Vòng lặp tự sửa
goi: lay(tra_loi)
nhap: tra_loi = ["Đây ạ: {ten: Lan}", "{'ten': 'Lan'}", "ten=Lan;tuoi=hai mươi", "ten=Lan;tuoi=20"] :: Các câu trả lời lần lượt, viết gọn dạng tên=giá trị
mau: Đúng ngay lần đầu | tra_loi=["ten=Lan;tuoi=20"]
mau: Mãi không xong | tra_loi=["không biết", "không biết", "không biết", "không biết"]
kiem: 1 <= len(tra_loi) <= 5 and all(isinstance(t, str) for t in tra_loi) :: 1 tới 5 câu trả lời.
ve: hang tra_loi | sang=[lan] if lan is not None else [] | ten=Model trả về, lần lượt
ve: tu {"ten": o.get("ten", ""), "tuoi": o.get("tuoi", "")} | ten=Đọc được gì
ve: hang loi | ten=Lỗi gửi lại cho model
---
#%%
def lay(tra_loi):
    lan, o, loi = None, {}, []
    for lan in range(min(4, len(tra_loi))):  #= Tối đa 4 lần
        chu, loi = tra_loi[lan], []
        o = dict(p.split("=", 1) for p in chu.split(";") if "=" in p)  #= Đọc câu trả lời  #: Lần {lan + 1}: nhận "{chu}". Đọc được {len(o)} trường.
        if "ten" not in o:
            loi.append("thiếu trường ten")
        if "tuoi" not in o:
            loi.append("thiếu trường tuoi")
        elif not o["tuoi"].isdigit():
            loi.append(f"tuoi phải là số nguyên, đang là '{o['tuoi']}'")
        loi = list(loi)  #= Kiểm tra từng trường theo schema  #: {"Không có lỗi nào." if not loi else "Lỗi: " + "; ".join(loi) + "."}
        if not loi:  #= Hết lỗi thì dùng được  #: || Đúng hình dạng rồi, trả về cho chương trình. || Gửi lại cả câu trả lời cũ lẫn danh sách lỗi, yêu cầu sửa.
            return o
    return None  #= Hết lượt thì báo lỗi, không trả về dữ liệu hỏng  #: Hết lượt. Ném lỗi còn hơn đưa dữ liệu hỏng đi tiếp.
:::

# 5. Tự code: lấy JSON cho bằng được
> Hàm nhỏ mà dự án LLM nào cũng có.

:::code lay-json
:::

# 6. Trong AI: Pydantic làm cô văn thư
> Chạy ngay ở đây với Pydantic thật.

:::chay co_van_thu.py
from typing import Literal
from pydantic import BaseModel, Field, ValidationError
class PhanHoi(BaseModel):  #: Tờ khai: ba ô, mỗi ô có luật.
    ly_do: str = Field(min_length=5)  #: Bắt nêu lý do **trước**, để model suy nghĩ rồi mới chọn nhãn.
    loai: Literal["giao_cham", "hong_hang", "khen", "khac"]  #: Chỉ được chọn một trong bốn.
    muc_do: int = Field(ge=1, le=5)  #: Từ 1 tới 5.
ba_cau = [
    '{"ly_do": "Khách chờ 5 ngày", "loai": "giao_cham", "muc_do": 4}',
    '{"ly_do": "ok", "loai": "giao chậm", "muc_do": "4"}',
    '{"loai": "khen", "muc_do": 9}',
]
for chu in ba_cau:
    try:
        print("đạt:", PhanHoi.model_validate_json(chu))  #: Đọc JSON, kiểm mọi luật, trả về một object.
    except ValidationError as e:
        print("trả lại:")
        for l in e.errors():  #: Lỗi nói rõ **ô nào** và **sai gì**. Gửi nguyên văn cho model thì nó sửa được.
            print("   ", ".".join(map(str, l["loc"])), "|", l["msg"])
print("schema gửi cho model có các trường:", list(PhanHoi.model_json_schema()["properties"]))
:::

Để ý trường hợp thứ hai: `"4"` là chuỗi nhưng Pydantic tự đổi thành số, không báo lỗi. Muốn chặt hơn thì bật `strict=True`.

# 7. Lỗi hay gặp
> Schema quá chặt cũng gây hại.

:::hoi loi-1 tay
Schema bắt buộc có `ma_so_thue`. Hóa đơn không ghi mã số thuế. Model làm gì?
- [ ] Để trống trường đó, vì nó biết hóa đơn không ghi :: Schema không cho phép.
- [x] Bịa ra một mã trông rất thật :: Bạn đã ép nó phải có câu trả lời. Cho phép `None`, và mô tả rõ "không thấy thì để null".
- [ ] Báo lỗi :: Với constrained decoding, nó chỉ có thể điền cho đúng hình dạng.
:::

:::hoi loi-2
JSON bị cắt ngang vì hết `max_tokens`. In ra gì?
```
import json
try:
    json.loads('{"mon": ["phở", "bún')
except json.JSONDecodeError as e:
    print("Unterminated string" in str(e))
```
- [x] True :: Trông như model viết JSON sai, thật ra là bị cắt. Kiểm tra `stop_reason` **trước** khi đổ lỗi cho model, gửi lại y nguyên thì vẫn bị cắt.
- [ ] False :: Thông báo nói đúng là chuỗi chưa đóng.
- [ ] {"mon": ["phở", "bún"]} :: Không tự đóng giúp.
:::

# 8. Bài tập
> Bài cuối là constrained decoding thu nhỏ.

:::baitap tim-json kiem-schema tv-pydantic ep-sinh
:::

# 9. Kiểm tra
> Nhớ cô văn thư và tờ khai.

:::giaithich giai-thich
Bạn cần LLM trả về dữ liệu cho chương trình dùng. Làm thế nào để đáng tin?
- Khai báo schema với kiểu, giới hạn và mô tả từng trường.
- Dùng structured outputs nếu có, để đầu ra luôn đúng hình dạng.
- Kiểm tra lại bằng code, sai thì gửi lỗi cụ thể cho model sửa, có giới hạn số lần.
- Cho phép giá trị trống khi không có thông tin, và nhớ rằng đúng hình dạng chưa chắc đúng sự thật.
:::

:::hoi kt-1 tay
Constrained decoding làm gì ở mỗi token?
- [x] Loại các token làm hỏng schema trước khi rút :: Như top-k, nhưng luật là ngữ pháp thay vì thứ hạng.
- [ ] Sinh hết cả câu, kiểm tra JSON, sai thì chạy lại từ đầu :: Đó là vòng lặp tự sửa.
- [ ] Dạy lại model :: Trọng số không đổi.
:::
