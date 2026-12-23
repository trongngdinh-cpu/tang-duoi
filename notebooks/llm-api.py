# %% [markdown]
# # Gọi một LLM thật bằng HTTP thuần
# Đi cùng ba bài **Gọi LLM qua API**, **Đầu ra có cấu trúc** và **Cho LLM gọi hàm**.
#
# Model chạy ngay trên máy này bằng [Ollama](https://ollama.com), không cần khóa, không tốn tiền. Các API trả phí có cùng ý tưởng, chỉ khác tên trường. Không dùng SDK nào, để thấy rõ gửi gì và nhận gì.
#
# Model ở đây rất nhỏ (3 tỉ tham số) nên sẽ có lúc trả lời dở. Càng dễ thấy vì sao phải kiểm tra.
# %%
import json
import shutil
import subprocess
import time

import requests

MODEL, URL = "qwen2.5:3b", "http://127.0.0.1:11434"
if not shutil.which("ollama"):  # trên Colab
    subprocess.run("curl -fsSL https://ollama.com/install.sh | sh", shell=True, check=True, capture_output=True)
try:
    requests.get(URL, timeout=2)
except requests.ConnectionError:
    subprocess.Popen(["ollama", "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(5)
subprocess.run(["ollama", "pull", MODEL], check=True, capture_output=True)
print("sẵn sàng:", MODEL)
# %% [markdown]
# ## 1. Một request, một response
# %%
def goi(tin, **them):
    r = requests.post(f"{URL}/api/chat", json={"model": MODEL, "messages": tin, "stream": False, "options": {"temperature": 0, "seed": 0, "num_predict": 300}} | them, timeout=600)
    r.raise_for_status()
    return r.json()


r = goi([{"role": "user", "content": "Thủ đô của Pháp? Trả lời một từ."}])
print(json.dumps({k: r[k] for k in ("message", "done_reason", "prompt_eval_count", "eval_count")}, ensure_ascii=False, indent=1))
# %% [markdown]
# `done_reason` là lý do dừng, hai số cuối là token vào và ra. Đủ bốn thứ mà bài học dặn phải đọc.
#
# ## 2. Nó không nhớ gì
# %%
print("hỏi rời  :", goi([{"role": "user", "content": "Tôi tên gì? Trả lời ngắn."}])["message"]["content"])
tin = [{"role": "user", "content": "Tôi tên Trọng."}, {"role": "assistant", "content": "Chào Trọng!"}, {"role": "user", "content": "Tôi tên gì? Trả lời ngắn."}]
print("gửi cả hội thoại:", goi(tin)["message"]["content"])
# %% [markdown]
# ## 3. Bị cắt ngang
# %%
r = goi([{"role": "user", "content": "Kể tên 20 tỉnh thành Việt Nam."}], options={"temperature": 0, "num_predict": 15})
print(r["done_reason"], "|", r["message"]["content"])
# %% [markdown]
# ## 4. Streaming
# Mỗi dòng là một JSON. Đo thời gian tới chữ đầu tiên và tốc độ sau đó.
# %%
t0, dau, n = time.time(), None, 0
with requests.post(f"{URL}/api/chat", json={"model": MODEL, "messages": [{"role": "user", "content": "Giải thích gradient descent cho học sinh lớp 10, 3 câu."}], "options": {"temperature": 0, "seed": 0}}, stream=True, timeout=600) as r:
    for dong in r.iter_lines():
        d = json.loads(dong)
        if d["message"]["content"]:
            dau = dau or time.time() - t0; n += 1
            print(d["message"]["content"], end="", flush=True)
print(f"\n\nchữ đầu sau {dau:.1f} giây, rồi {n / (time.time() - t0 - dau):.0f} mảnh mỗi giây")
# %% [markdown]
# ## 5. Ép đầu ra theo schema
# Cùng một câu hỏi, chỉ dặn và có ép.
# %%
email = "Chào shop, em mua 2 áo thun giá 350 nghìn hôm 5/3 mà tới giờ chưa nhận được, em cần gấp. Lan, 0900 000 000"
hoi = [{"role": "user", "content": f"Trích thông tin từ email sau thành JSON.\n<email>\n{email}\n</email>"}]
schema = {"type": "object", "required": ["ten", "van_de", "gap", "so_tien"], "properties": {
    "ten": {"type": "string"}, "van_de": {"type": "string", "enum": ["giao_cham", "hong_hang", "doi_tra", "khac"]},
    "gap": {"type": "boolean"}, "so_tien": {"type": ["integer", "null"], "description": "tổng tiền, tính bằng đồng"}}}
print("CHỈ DẶN:\n", goi(hoi)["message"]["content"][:400])
print("\nCÓ ÉP:\n", json.loads(goi(hoi, format=schema)["message"]["content"]))
# %% [markdown]
# Để ý `so_tien`: đúng kiểu số nguyên, nhưng có đúng **giá trị** không? Schema không trả lời được câu đó.
#
# ## 6. Gọi hàm
# Vòng lặp y hệt bài tập, chỉ thay model giả bằng model thật.
# %%
def thoi_tiet(noi):
    kho = {"huế": "28 độ, mưa", "hà nội": "31 độ, nắng"}
    if noi.lower() not in kho:
        raise ValueError(f"không có dữ liệu cho {noi}, chỉ có: Huế, Hà Nội")
    return kho[noi.lower()]


def tinh_tong(cac_so):
    return sum(cac_so)


CONG_CU = [{"type": "function", "function": {"name": "thoi_tiet", "description": "Thời tiết hiện tại ở một thành phố Việt Nam.", "parameters": {"type": "object", "properties": {"noi": {"type": "string", "description": "tên thành phố, ví dụ Huế"}}, "required": ["noi"]}}},
           {"type": "function", "function": {"name": "tinh_tong", "description": "Cộng một danh sách số.", "parameters": {"type": "object", "properties": {"cac_so": {"type": "array", "items": {"type": "number"}}}, "required": ["cac_so"]}}}]
HAM = {"thoi_tiet": thoi_tiet, "tinh_tong": tinh_tong}


def chay(hoi, toi_da=6):
    tin = [{"role": "user", "content": hoi}]
    for lan in range(1, toi_da + 1):
        m = goi(tin, tools=CONG_CU)["message"]
        tin.append(m)
        if not m.get("tool_calls"):
            return m["content"], lan
        for g in m["tool_calls"]:
            ten, doi = g["function"]["name"], g["function"]["arguments"]
            try:
                kq = str(HAM[ten](**doi))
            except Exception as e:
                kq = f"lỗi: {e}"
            print(f"  lần {lan}: {ten}({json.dumps(doi, ensure_ascii=False)}) → {kq}")
            tin.append({"role": "tool", "tool_name": ten, "content": kq})
    raise RuntimeError("quá số lần")


for h in ("Huế và Hà Nội hôm nay thời tiết thế nào?", "Tính tổng 1234, 5678 và 91011.", "Thời tiết ở Cần Thơ?"):
    print("HỎI:", h); print("ĐÁP: {} (gọi model {} lần)\n".format(*chay(h)))
# %% [markdown]
# ## Tự làm
# 1. Viết lại mô tả của `thoi_tiet` cho thật mơ hồ ("lấy dữ liệu"). Model còn chọn đúng không?
# 2. Bỏ `format=schema` và thay bằng vòng lặp tự sửa bạn viết ở bài Đầu ra có cấu trúc. Trung bình mất mấy lần gọi?
# 3. Đổi `goi` sang API trả phí bạn có khóa. Chỉ một hàm phải sửa.
