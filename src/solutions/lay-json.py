import json
from pydantic import ValidationError

def lay(model, prompt, Kieu, so_lan=3):
    so_do = json.dumps(Kieu.model_json_schema(), ensure_ascii=False)  #: Schema sinh tự động từ class, không viết tay.
    tin = [{"role": "user", "content": f"{prompt}\n\nChỉ trả về một object JSON đúng schema sau:\n{so_do}"}]
    for _ in range(so_lan):
        chu = model(tin)  #: Hỏi model.
        try:
            return Kieu.model_validate_json(chu[chu.find("{"):chu.rfind("}") + 1])  #: Cắt lấy phần giữa hai dấu ngoặc nhọn rồi kiểm. Đạt thì xong.
        except ValidationError as e:
            loi = "\n".join(f"- {'.'.join(map(str, l['loc'])) or 'toàn bộ'}: {l['msg']}" for l in e.errors())  #: Gom mọi lỗi thành danh sách dễ đọc.
        tin = [*tin, {"role": "assistant", "content": chu}, {"role": "user", "content": f"JSON chưa đúng:\n{loi}\nSửa lại và chỉ trả về JSON."}]  #: Đưa lại câu trả lời hỏng kèm danh sách lỗi, để model biết phải sửa **chỗ nào**.
    raise ValueError(f"sau {so_lan} lần vẫn hỏng:\n{loi}")  #: Hết lượt thì báo lỗi rõ ràng, không trả về thứ dở dang.
