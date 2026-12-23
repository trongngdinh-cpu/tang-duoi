# %% [markdown]
# # Agent từ đầu, với một LLM thật
# Đi cùng Phase 9. Vòng lặp chỉ khoảng 25 dòng, không framework. Model `qwen2.5:3b` chạy tại chỗ bằng [Ollama](https://ollama.com).
#
# Model này rất nhỏ. Càng tốt cho việc học: bạn sẽ thấy nó hỏng, đọc vết, sửa công cụ, rồi **đo** xem có khá hơn không.
# %%
import json
import re
import shutil
import statistics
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
# ## 1. Thế giới của agent
# Một cửa hàng nhỏ. Agent chỉ biết những gì công cụ cho nó thấy.
# %%
KHACH = {"KH12": "Lan Nguyễn", "KH40": "Lan Ngô", "KH07": "Nam Trần", "KH33": "Hà Lê"}
DON = [("D1", "KH12", "áo len", 320, "da_giao", "2026-11-02"), ("D2", "KH12", "mũ", 90, "dang_giao", "2026-12-15"), ("D3", "KH12", "khăn", 150, "dang_giao", "2026-12-18"),
       ("D4", "KH07", "giày", 740, "da_giao", "2026-10-20"), ("D5", "KH07", "tất", 60, "da_giao", "2026-12-01"), ("D6", "KH33", "ba lô", 510, "da_huy", "2026-12-05"), ("D7", "KH40", "áo mưa", 120, "da_giao", "2026-09-09")]
VIEC = [("Khách Lan Nguyễn có mấy đơn đang giao?", lambda t: bool(re.search(r"\b(2|hai) đơn", t.lower()))),
        ("Tổng tiền tất cả đơn của khách Nam Trần là bao nhiêu nghìn?", lambda t: "800" in t),
        ("Đơn gần đây nhất của Lan Nguyễn mua món gì?", lambda t: "khăn" in t.lower() and "áo len" not in t.lower()),
        ("Khách Hà Lê có đơn nào bị hủy không, đơn đó mua gì?", lambda t: "ba lô" in t.lower())]
# %% [markdown]
# ## 2. Vòng lặp
# Bốn lý do dừng: xong, hết bước, mắc kẹt, và model viết lời gọi hàm hỏng cú pháp ba lần liền.
# %%
def agent(viec, ham, mo_ta, hat=0, nhiet=0.0, max_buoc=8, noi=False):
    tin = [{"role": "system", "content": "Bạn là trợ lý cửa hàng. Dùng công cụ để tra dữ liệu, không được đoán. Trả lời một câu ngắn bằng tiếng Việt."}, {"role": "user", "content": viec}]
    token, gan = 0, []
    for buoc in range(1, max_buoc + 1):
        for thu in range(3):  # model nhỏ có lúc viết lời gọi hàm hỏng cú pháp, Ollama trả về 500. Đổi hạt giống rồi thử lại
            r = requests.post(f"{URL}/api/chat", json={"model": MODEL, "messages": tin, "tools": mo_ta, "stream": False, "options": {"temperature": nhiet, "seed": hat + 100 * thu, "num_predict": 250, "num_ctx": 6000}}, timeout=600)
            if r.status_code != 500:
                break
        else:
            return {"tra_loi": "", "ly_do": "hỏng cú pháp", "buoc": buoc, "token": token}
        r.raise_for_status(); d = r.json(); m = d["message"]; token += d.get("prompt_eval_count", 0) + d.get("eval_count", 0)
        tin.append(m)
        if not m.get("tool_calls"):
            if noi: print(f"  → {m['content']}")
            return {"tra_loi": m["content"], "ly_do": "xong", "buoc": buoc, "token": token}
        for g in m["tool_calls"]:
            ten, doi = g["function"]["name"], g["function"]["arguments"]
            if ten not in ham:
                kq = f"lỗi: không có hàm {ten}, chỉ có {', '.join(ham)}"
            else:
                try:
                    kq = str(ham[ten](**doi))
                except Exception as e:
                    kq = f"lỗi: {e}"
            if noi: print(f"  {buoc}. {ten}({json.dumps(doi, ensure_ascii=False)}) → {kq[:150]}")
            tin.append({"role": "tool", "tool_name": ten, "content": kq}); gan = (gan + [(ten, str(doi), kq)])[-3:]
        if len(gan) == 3 and len(set(gan)) == 1:
            return {"tra_loi": "", "ly_do": "mắc kẹt", "buoc": buoc, "token": token}
    return {"tra_loi": "", "ly_do": "hết bước", "buoc": max_buoc, "token": token}


def cong_cu(ten, mo_ta, **tham_so):
    return {"type": "function", "function": {"name": ten, "description": mo_ta, "parameters": {"type": "object", "properties": {k: {"type": "string", "description": v} for k, v in tham_so.items()}, "required": list(tham_so)}}}
# %% [markdown]
# ## 3. Bộ công cụ thô
# Bọc thẳng hai bảng dữ liệu, như nhiều người vẫn làm lần đầu.
# %%
def get_customers():
    return json.dumps([{"id": k, "n": v} for k, v in KHACH.items()], ensure_ascii=False)


def get_orders(id):
    return json.dumps([{"o": o, "p": p, "v": v, "s": {"da_giao": 1, "dang_giao": 2, "da_huy": 3}[s], "t": t} for o, k, p, v, s, t in DON if k == id], ensure_ascii=False)


THO = ({"get_customers": get_customers, "get_orders": get_orders}, [cong_cu("get_customers", "get data"), cong_cu("get_orders", "get orders", id="id")])
for v, _ in VIEC:
    print("VIỆC:", v); agent(v, *THO, noi=True)
# %% [markdown]
# Đọc từng vết. Nó biết `s: 2` nghĩa là gì không? Có gọi `get_customers` trước không, hay điền luôn tên khách vào `id`?
#
# ## 4. Bộ công cụ theo việc
# Cùng dữ liệu, cùng model, cùng vòng lặp. Chỉ đổi tên, mô tả, dạng kết quả và lời báo lỗi.
# %%
TEN_TRANG_THAI = {"dang_giao": "đang giao", "da_giao": "đã giao", "da_huy": "đã hủy"}


def don_cua_khach(ten_khach):
    trung = [k for k, t in KHACH.items() if ten_khach.lower() in t.lower()]
    if len(trung) != 1:
        raise ValueError(f"{'không có' if not trung else 'có nhiều'} khách khớp với '{ten_khach}'. Hãy dùng đúng họ tên, ví dụ: {', '.join(KHACH.values())}")
    ds = sorted((d for d in DON if d[1] == trung[0]), key=lambda d: d[5], reverse=True)
    dem = {s: sum(d[4] == s for d in ds) for s in ("dang_giao", "da_giao", "da_huy")}
    return f"{KHACH[trung[0]]} có {len(ds)} đơn, tổng {sum(d[3] for d in ds)} nghìn (đang giao {dem['dang_giao']}, đã giao {dem['da_giao']}, đã hủy {dem['da_huy']}). Mới nhất trước: " + "; ".join(f"{t} {p} {v} nghìn {TEN_TRANG_THAI[s]}" for _, _, p, v, s, t in ds)


THEO_VIEC = ({"don_cua_khach": don_cua_khach}, [cong_cu("don_cua_khach", "Tra mọi đơn hàng của một khách: số đơn, tổng tiền, trạng thái, danh sách từ mới tới cũ. Dùng cho mọi câu hỏi về đơn hàng của khách.", ten_khach="họ tên đầy đủ của khách, ví dụ Nam Trần")])
for v, _ in VIEC:
    print("VIỆC:", v); agent(v, *THEO_VIEC, noi=True)
# %% [markdown]
# ## 5. Đo, đừng cảm nhận
# Mỗi việc chạy 5 lần với nhiệt độ 0,7. Hai con số: tỉ lệ đúng trung bình, và tỉ lệ việc mà **cả 5 lần đều đúng**. Người dùng thật cảm nhận con số thứ hai.
# %%
LAN = 5
print(f"{'':12}{'đúng':>7}{'cả 5 lần':>10}{'bước':>7}{'token':>8}   dừng vì")
for ten, bo in (("thô", THO), ("theo việc", THEO_VIEC)):
    kq = {v: [agent(v, *bo, hat=h, nhiet=0.7) for h in range(LAN)] for v, _ in VIEC}
    dung = {v: [r["ly_do"] == "xong" and kiem(r["tra_loi"]) for r in kq[v]] for v, kiem in VIEC}
    phang = [r for ds in kq.values() for r in ds]
    ly_do = {l: sum(r["ly_do"] == l for r in phang) for l in ("xong", "hết bước", "mắc kẹt", "hỏng cú pháp")}
    print(f"{ten:12}{statistics.mean(x for d in dung.values() for x in d):7.0%}{statistics.mean(all(d) for d in dung.values()):10.0%}{statistics.mean(r['buoc'] for r in phang):7.1f}{statistics.mean(r['token'] for r in phang):8.0f}   {ly_do}")
# %% [markdown]
# Bốn việc và năm lần chạy là rất ít. Nó đủ để thấy khác biệt lớn, không đủ để so hai bộ công cụ gần bằng nhau.
#
# **Hai lỗi thật đã gặp khi viết notebook này**, cả hai chỉ lộ ra khi đọc vết:
#
# - Hàm kiểm đầu tiên cho câu 1 chỉ tìm chữ số 2. Model trả lời "3 đơn đang giao... ngày 2026-12-18" vẫn được chấm đạt. Bộ chấm cũng là code, cũng có bug.
# - Công cụ từng trả về `da huy` không dấu. Model đọc thành "ba lô da huy", tưởng là chất liệu. Kết quả của công cụ là chữ cho model đọc, nên viết cho đàng hoàng.
#
# ## Tự làm
# 1. Thêm việc "Khách Tuấn Đỗ có mấy đơn?" với hàm kiểm là câu trả lời nói không có khách này. Bộ nào bịa?
# 2. Sửa **một** thứ ở bộ thô (đổi `s` thành chữ, hoặc viết lại mô tả) rồi đo lại. Thứ nào đáng giá nhất?
# 3. Thêm hàm `huy_don(ma_don)` cần người duyệt: hỏi bằng `input()` trước khi chạy.
