import json
from pydantic import ValidationError

def lay(model, prompt, Kieu, so_lan=3):
    so_do = json.dumps(Kieu.model_json_schema(), ensure_ascii=False)
    tin = [{"role": "user", "content": f"{prompt}\n\nChỉ trả về một object JSON đúng schema sau:\n{so_do}"}]
    for _ in range(so_lan):
        chu = model(tin)
        try:
            return Kieu.model_validate_json(chu[chu.find("{"):chu.rfind("}") + 1])
        except ValidationError as e:
            loi = "\n".join(f"- {'.'.join(map(str, l['loc'])) or 'toàn bộ'}: {l['msg']}" for l in e.errors())
        tin = [*tin, {"role": "assistant", "content": chu}, {"role": "user", "content": f"JSON chưa đúng:\n{loi}\nSửa lại và chỉ trả về JSON."}]
    raise ValueError(f"sau {so_lan} lần vẫn hỏng:\n{loi}")
