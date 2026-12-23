---
title: Cho LLM gọi hàm
phase: 8
order: 4
summary: Model không chạy được gì cả. Nó chỉ viết ra "hãy gọi hàm này với đối số này", code của bạn mới là kẻ ra tay.
pattern: model đề nghị, code thực hiện, kết quả gửi lại
needs: [dau-ra-json, decorator]
mainTask: tool-loop
lab:
  id: tool-calling
  title: Ai làm gì trong một lần gọi hàm
  text: Tin nhắn đi qua đi lại giữa ứng dụng và model, từng cái một.
sources:
  - "Claude Docs, Tool use overview | https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview | tool_use, tool_result và vòng lặp"
  - "OpenAI, Function calling | https://developers.openai.com/api/docs/guides/function-calling | Cùng ý tưởng, tên trường khác"
---

# 1. Bây giờ là mấy giờ
> Hỏi LLM "bây giờ là mấy giờ?". Nó làm sao biết được?

:::hoi doan-1 tay
Bạn cho nó một "công cụ" tên `xem_gio`. Khi cần, ai là người chạy hàm đó?
- [ ] Model tự chạy trên máy chủ của hãng :: Model chỉ sinh ra chữ.
- [x] Chương trình của bạn :: Model viết ra yêu cầu "gọi xem_gio", **dừng lại**. Code của bạn chạy hàm, gửi kết quả vào, model viết tiếp.
- [ ] Trình duyệt của người dùng :: Chỉ khi bạn viết code như vậy.
:::

:::hoi nhac-1 tay
Nhắc bài Đầu ra có cấu trúc. Đối số của hàm mà model đưa ra có đáng tin không?
- [x] Đúng hình dạng nếu có schema, còn nội dung thì phải kiểm tra như dữ liệu người dùng nhập :: Nó có thể đưa mã đơn hàng không tồn tại, hoặc của người khác.
- [ ] Luôn đúng, vì model đã được train riêng cho việc gọi hàm nên không bao giờ đưa ra giá trị sai :: Nó là chữ do model đoán.
- [ ] Không bao giờ dùng được :: Dùng được, chỉ cần kiểm tra.
:::

# 2. Gọi điện cho thư ký
> Giám đốc giỏi nhưng ngồi trong phòng kín, không cửa sổ, không máy tính.

Ông chỉ có một xấp giấy ghi: "Thư ký làm được: tra lịch, gửi email, xem kho". Cần gì thì viết ra giấy, luồn qua khe cửa, rồi **chờ**. Thư ký làm xong viết kết quả luồn vào.

Giám đốc không bao giờ tự gửi email. Và thư ký **có quyền từ chối**: "Sếp ơi, việc này phải hỏi kế toán đã."

# 3. Bốn tin nhắn
> Theo định dạng của Anthropic. OpenAI chỉ khác tên trường.

## Điều hay bị hiểu nhầm

**LLM không chạy hàm nào cả.** Nó chỉ biết viết chữ. "Gọi hàm" nghĩa là nó viết ra một mẩu JSON nói rằng "tôi muốn gọi hàm này với tham số này", rồi **dừng lại**. Chương trình của bạn đọc mẩu JSON, tự chạy hàm, rồi gửi kết quả cho nó đọc.

Vì vậy mọi quyền kiểm soát nằm ở bạn: bạn có thể từ chối, hỏi người dùng trước, hoặc trả về dữ liệu giả để thử.

**Vì sao cần?** Model không biết giờ hiện tại, không biết kho còn bao nhiêu hàng, và tính nhẩm hay sai. Hàm thì biết.

:::chay mot_vong.py
def ton_kho(ma):
    return {"A1": 12, "B2": 0}.get(ma, "không có mã này")
ham = {"ton_kho": ton_kho}  #: Bảng tra: tên hàm sang hàm thật. Chỉ những gì nằm trong bảng mới chạy được.
model_viet = {"type": "tool_use", "id": "t1", "name": "ton_kho", "input": {"ma": "B2"}}  #: Thứ model trả về. Chỉ là dữ liệu, chưa có gì chạy.
ket_qua = ham[model_viet["name"]](**model_viet["input"])  #: **Bạn** chạy. Hai dấu sao trải dict thành tham số có tên.
gui_lai = {"type": "tool_result", "tool_use_id": model_viet["id"], "content": str(ket_qua)}  #: Kèm đúng `id`, để model biết kết quả này của lần gọi nào.
print(gui_lai)
:::


**1. Bạn gửi** câu hỏi và danh sách công cụ:

```python
tools = [{
    "name": "thoi_tiet",
    "description": "Nhiệt độ và thời tiết hiện tại ở một thành phố Việt Nam. Không dùng cho dự báo.",
    "input_schema": {"type": "object", "properties": {"noi": {"type": "string"}}, "required": ["noi"]},
}]
```

**2. Model trả về** `stop_reason = "tool_use"` với khối:

```python
{"type": "tool_use", "id": "toolu_01", "name": "thoi_tiet", "input": {"noi": "Huế"}}
```

**3. Bạn chạy hàm** rồi gửi lại, **kèm đúng id**:

```python
{"role": "user", "content": [{"type": "tool_result", "tool_use_id": "toolu_01", "content": "28 độ, mưa"}]}
```

**4. Model viết** câu trả lời, hoặc gọi thêm hàm. Lặp tới khi nó nói xong.

**Mô tả công cụ là prompt.** Model chọn công cụ chỉ dựa vào tên và mô tả. Viết khi nào nên dùng, khi nào không, đơn vị là gì.

**Hàm hỏng thì gửi lỗi về** với `is_error: true`, đừng để cả chương trình sập. Đọc được "không có thành phố Hếu", nó thường tự sửa thành "Huế".

:::hoi vi-sao tay
Có 60 công cụ, model hay chọn nhầm. Làm gì trước?
- [ ] Đổi sang model lớn hơn, vì model nhỏ không nhớ nổi 60 công cụ :: Có thể giúp, nhưng tốn kém và chưa chữa gốc.
- [x] Giảm còn ít công cụ rõ ràng, gộp cái giống nhau, viết lại mô tả :: Người cũng chọn nhầm nếu có 60 nút tên na ná. Mỗi mô tả còn tốn token ở **mọi** lượt gọi.
- [ ] Viết hoa tên công cụ :: Không giúp gì.
:::

# 4. Tin nhắn qua lại
> Một câu hỏi cần hai lần gọi hàm.

:::thuat khoa=tool-loop
## Vòng lặp gọi hàm
goi: chay(kich_ban)
nhap: kich_ban = [["thoi_tiet", "Huế"], ["thoi_tiet", "Hà Nội"], ["nói", "Huế mưa, Hà Nội nắng"]] :: Model sẽ làm gì, lần lượt
mau: Gọi sai tên thành phố rồi tự sửa | kich_ban=[["thoi_tiet", "Hếu"], ["thoi_tiet", "Huế"], ["nói", "Huế đang mưa"]]
mau: Gọi hàm không tồn tại | kich_ban=[["dat_ve", "Huế"], ["nói", "Tôi không đặt vé được"]]
mau: Không cần hàm nào | kich_ban=[["nói", "Chào bạn"]]
kiem: 1 <= len(kich_ban) <= 5 and all(len(b) == 2 for b in kich_ban) :: 1 tới 5 bước, mỗi bước là tên hàm và đối số, hoặc "nói" và câu trả lời.
ve: hang tin | sang=[len(tin) - 1] if tin else [] | ten=Danh sách tin nhắn, dài dần
ve: tu {"ai đang làm": ai, "số lần gọi model": lan} | ten=Trạng thái
---
#%%
KHO = {"Huế": "28 độ, mưa", "Hà Nội": "31 độ, nắng"}
def chay(kich_ban):
    tin, lan, ai = ["user: hỏi thời tiết"], 0, "ứng dụng"
    for ten, doi in kich_ban:  #= Gửi mọi tin nhắn cho model
        lan, ai = lan + 1, "model"
        if ten == "nói":  #= Model nói xong hay muốn gọi hàm?  #: || Lần {lan}: model viết câu trả lời. || Lần {lan}: model dừng lại, đề nghị gọi {ten}("{doi}").
            tin.append(f"assistant: {doi}")
            return doi  #= Không gọi hàm nữa thì xong  #: Trả lời người dùng: "{doi}". Đã gọi model {lan} lần.
        tin.append(f"assistant: gọi {ten}({doi})")
        ai = "code của bạn"
        kq = KHO.get(doi, f"lỗi: không có {doi}") if ten == "thoi_tiet" else f"lỗi: không có hàm {ten}"
        tin.append(f"kết quả: {kq}")  #= Code chạy hàm, gửi kết quả hoặc lỗi về  #: Code của bạn chạy hàm. {"Hàm hỏng, gửi lỗi về để model tự xoay xở." if "lỗi" in kq else "Kết quả: " + kq + "."}
    return None  #: Kịch bản hết mà model chưa nói xong.
:::

# 5. Tự code: vòng lặp gọi hàm
> Thứ này cộng thêm chút nữa là thành agent, ở phase sau.

:::code tool-loop
:::

# 6. Trong AI: hàm Python thành công cụ
> Một decorator đọc type hint và docstring để tự sinh schema.

:::chay tu_sinh_schema.py
import inspect
import json
from typing import get_type_hints
KIEU = {str: "string", int: "integer", float: "number", bool: "boolean"}  #: Kiểu Python đổi sang tên kiểu của JSON Schema.
def cong_cu(f):  #: Decorator: nhận một hàm, gắn thêm schema, trả lại chính hàm đó.
    ts = get_type_hints(f)  #: Kiểu của từng tham số, đọc từ type hint.
    ky = inspect.signature(f).parameters  #: Danh sách tham số, kèm giá trị mặc định.
    f.schema = {
        "name": f.__name__,
        "description": inspect.getdoc(f),  #: Docstring thành mô tả. Vì vậy docstring phải viết cho **model** đọc.
        "input_schema": {
            "type": "object",
            "properties": {k: {"type": KIEU[ts[k]]} for k in ky},
            "required": [k for k, p in ky.items() if p.default is p.empty],  #: Tham số không có giá trị mặc định thì bắt buộc.
        },
    }
    return f
@cong_cu
def doi_tien(so: float, tu: str, sang: str = "VND"):
    """Đổi tiền theo tỉ giá hôm nay. Dùng khi người dùng hỏi một số tiền ngoại tệ bằng bao nhiêu."""
    return so * {"USD": 26000, "EUR": 30000}[tu]
print(json.dumps(doi_tien.schema, ensure_ascii=False, indent=2))
yeu_cau = {"name": "doi_tien", "input": {"so": 5, "tu": "USD"}}  #: Thứ model trả về.
ham = {"doi_tien": doi_tien}
print("chạy:", ham[yeu_cau["name"]](**yeu_cau["input"]))
:::

Các framework agent đều có một decorator như vậy. Giờ bạn biết bên trong nó có gì.

# 7. Lỗi hay gặp
> Lỗi thứ nhất là lỗ hổng bảo mật.

:::hoi loi-1 tay
Công cụ `tinh(bieu_thuc)` viết bằng `return eval(bieu_thuc)`. Vì sao nguy hiểm?
- [ ] `eval` chạy chậm hơn nhiều so với tự viết bộ tính, nên khi nhiều người dùng cùng lúc thì máy chủ sẽ bị nghẽn lại :: Chậm không phải vấn đề.
- [x] Chuỗi do model viết có thể là lệnh xóa file, và nội dung đó có thể đến từ một trang web model vừa đọc :: Đối số là dữ liệu **không tin cậy**. Tự viết bộ tính chỉ cho phép số và phép toán.
- [ ] eval cho kết quả sai :: Kết quả vẫn đúng với phép tính bình thường.
:::

:::hoi loi-2
Model gọi hai hàm cùng lúc, bạn chỉ trả kết quả của một. In ra các id còn thiếu?
```
goi = [{"id": "t1"}, {"id": "t2"}]
tra = [{"tool_use_id": "t1"}]
print({g["id"] for g in goi} - {t["tool_use_id"] for t in tra})
```
- [x] {'t2'} :: API sẽ từ chối request với lỗi 400: mỗi `tool_use` phải có đúng một `tool_result` ở tin nhắn ngay sau. Hàm hỏng cũng phải trả, với nội dung là lỗi.
- [ ] set() :: Còn một lời gọi chưa có kết quả.
- [ ] {'t1'} :: t1 đã có kết quả.
:::

# 8. Bài tập
> Bài giữa thay cho `eval`.

:::baitap tu-sinh-schema may-tinh-an-toan goi-song-song
:::

# 9. Kiểm tra
> Nhớ giám đốc trong phòng kín.

:::giaithich giai-thich
Kể lại những gì xảy ra khi người dùng hỏi thời tiết và model có công cụ thời tiết.
- Ứng dụng gửi câu hỏi kèm tên, mô tả và schema của công cụ.
- Model trả về yêu cầu gọi hàm với đối số rồi dừng, chính nó không chạy gì.
- Code của ứng dụng kiểm tra đối số, chạy hàm, gửi kết quả hoặc lỗi về kèm đúng id.
- Model đọc kết quả rồi viết câu trả lời, hoặc gọi thêm hàm.
:::

:::hoi kt-1 tay
Model gọi `xoa_tai_khoan(id=42)`. Code nên làm gì?
- [ ] Chạy ngay, vì model đã đọc cả cuộc trò chuyện rồi mới quyết định :: Model đoán chữ, không chịu trách nhiệm.
- [x] Kiểm tra quyền của người dùng hiện tại và xin xác nhận trước :: Hành động không quay lại được thì phải có người bấm nút. Quyền do code kiểm tra, không phải do prompt.
- [ ] Bỏ qua yêu cầu :: Phải trả về một kết quả, dù là "bị từ chối".
:::
