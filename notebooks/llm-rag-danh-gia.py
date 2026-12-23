# %% [markdown]
# # Đánh giá RAG: tắt từng thứ rồi đo lại
# Đi cùng bài **Đánh giá RAG từng khâu** của Phase 10. Kho là các bài học của web này, embedding `bge-m3`, model `qwen2.5:3b`, chạy bằng [Ollama](https://ollama.com).
#
# Hai câu hỏi cần trả lời bằng số liệu: thành phần nào của khâu tìm đáng giữ, và model có bám vào tài liệu không.
# %%
import json
import math
import re
import shutil
import subprocess
import time
from collections import Counter
from pathlib import Path

import numpy as np
import requests

MODEL, NHUNG, URL = "qwen2.5:3b", "bge-m3", "http://127.0.0.1:11434"
if not shutil.which("ollama"):  # trên Colab
    subprocess.run("curl -fsSL https://ollama.com/install.sh | sh", shell=True, check=True, capture_output=True)
try:
    requests.get(URL, timeout=2)
except requests.ConnectionError:
    subprocess.Popen(["ollama", "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(5)
for m in (MODEL, NHUNG):
    subprocess.run(["ollama", "pull", m], check=True, capture_output=True)
KHO = Path("../src/content/bai")
if not KHO.exists():  # trên Colab
    subprocess.run("git clone -q --depth 1 https://github.com/trongngdinh-cpu/tang-duoi", shell=True, check=True)
    KHO = Path("tang-duoi/src/content/bai")
# %% [markdown]
# ## 1. Bộ câu hỏi thử
# Ba loại, vì mỗi cách tìm mù ở một chỗ khác nhau: hỏi bằng **từ khác** với bài học, hỏi bằng **tên hàm hay thuật ngữ**, và hỏi điều **không có** trong kho.
# %%
NGHIA = {"làm sao để hàm nhớ kết quả đã tính, lần sau khỏi tính lại": {"dp-1d", "de-quy", "decorator"}, "tủ gửi đồ có số để lấy ra ngay lập tức": {"hash-table", "dict-set"},
         "model học thuộc đề thi cũ nên điểm cao mà thi thật thì kém": {"bias-variance", "ml-la-gi", "chia-tap"}, "mỗi từ liếc nhìn các từ khác để hiểu nghĩa": {"self-attention", "multi-head"},
         "giảm dung lượng model bằng cách dùng số ít bit hơn": {"luong-tu-hoa"}, "chỉ dạy thêm hai ma trận nhỏ thay vì cả model": {"lora"}, "vì sao máy cộng 0.1 với 0.2 không ra 0.3": {"so-va-chu", "nhi-phan"},
         "xuống núi trong sương mù, dò chân tìm chỗ dốc nhất": {"gradient-descent", "gradient"}, "chữ hiện ra dần dần cho đỡ sốt ruột": {"streaming"}, "bắt model trả về đúng các trường mình cần": {"dau-ra-json"},
         "hai luồng cùng sửa một biến thì hỏng": {"dong-thoi", "tien-trinh"}, "ảnh bị dịch vài pixel vẫn nhận ra con mèo": {"cnn"}, "model tự tin nói sai sự thật": {"gioi-han-llm"}, "chia khách hàng thành nhóm khi không có nhãn": {"k-means"},
         "hỏi 20 câu có hoặc không để đoán ra đáp án": {"decision-tree", "binary-search"}, "cắt chữ thành mảnh nhỏ để số hóa": {"bpe"}, "gọi điện mãi không ai bắt máy thì nên dừng lại một lúc": {"loi-thu-lai"},
         "máy sập giữa chừng thì chạy tiếp từ đâu": {"trang-thai"}, "hỏi ý kiến người trước khi làm việc nguy hiểm": {"con-nguoi-duyet"}, "nhiều cây bỏ phiếu thì đoán chuẩn hơn một cây": {"random-forest"}}
TU_KHOA = {"ACID": {"sql"}, "GIL trong Python": {"dong-thoi", "tien-trinh"}, "git rebase": {"git-nhom"}, "AdamW": {"toi-uu", "dropout"}, "GROUP BY HAVING": {"sql"}, "EXPLAIN trong SQL": {"sql-join-index"},
           "momentum trong optimizer": {"toi-uu"}, "đường cong ROC": {"do-phan-lop"}, "RoPE": {"vi-tri", "transformer"}, "JSON-RPC tools/call": {"mcp"}, "HNSW": {"vector-db", "knn"}, "GELU": {"mlp-forward"},
           "Matryoshka": {"chon-embedding"}, "mypy": {"type-hints"}, "Chinchilla": {"pretrain"}, "perplexity": {"ngram", "ham-loss", "giam-chieu"}, "__repr__": {"class-object", "ke-thua"}, "Semaphore": {"asyncio"},
           "top-p": {"sampling"}, "PCA": {"giam-chieu", "tri-rieng"}}
KHONG_CO = ["Học phí của Đại học Thủy lợi là bao nhiêu?", "Cách nấu phở bò tại nhà?", "Kubernetes khác Docker Swarm ở điểm nào?", "Ai vô địch World Cup 2018?", "Lịch nghỉ Tết năm nay thế nào?"]
CAU = [(c, d, "từ khác") for c, d in NGHIA.items()] + [(c, d, "từ khóa") for c, d in TU_KHOA.items()]
thieu = {x for _, d, _ in CAU for x in d} - {f.stem for f in KHO.glob("*.md")}
assert not thieu, thieu
print(len(CAU), "câu có đáp án,", len(KHONG_CO), "câu không có")
# %% [markdown]
# ## 2. Kho, hai cách nhúng
# %%
def doc(file):
    _, dau, than = file.read_text(encoding="utf8").split("---\n", 2)
    ten = re.search(r"^title: (.+)$", dau, re.M)[1].strip('"')
    than = re.sub(r"^:::.*?^:::$", "", than, flags=re.M | re.S)   # bỏ câu hỏi, minh họa, code
    for phan in re.split(r"^# ", than, flags=re.M)[1:]:
        muc, _, chu = phan.partition("\n")
        dang = []
        for d in re.split(r"\n\s*\n", chu.strip()):
            if dang and sum(len(x.split()) for x in dang) + len(d.split()) > 180:
                yield ten, re.sub(r"^\d+\. ", "", muc), "\n\n".join(dang); dang = []
            dang.append(d)
        yield ten, re.sub(r"^\d+\. ", "", muc), "\n\n".join(dang)


DOAN = [{"bai": f.stem, "ten": t, "muc": m, "chu": c} for f in sorted(KHO.glob("*.md")) for t, m, c in doc(f) if len(c.split()) >= 25]


def nhung(ds, lo=32):
    ra = []
    for i in range(0, len(ds), lo):
        r = requests.post(f"{URL}/api/embed", json={"model": NHUNG, "input": ds[i:i + lo]}, timeout=1200); r.raise_for_status(); ra += r.json()["embeddings"]
    v = np.array(ra, dtype=np.float32); return v / np.linalg.norm(v, axis=1, keepdims=True)


tran, day_du = [d["chu"] for d in DOAN], [f"{d['ten']}. {d['muc']}. {d['chu']}" for d in DOAN]
t = time.time(); V = {False: nhung(tran), True: nhung(day_du)}; Q = nhung([c for c, _, _ in CAU])
print(f"{len(DOAN)} đoạn, nhúng hai lần hết {time.time() - t:.0f} giây")
# %% [markdown]
# ## 3. Các thành phần của khâu tìm
# `tieu_de`: ghép tên bài và đề mục vào đoạn. `chu`: BM25. `nghia`: embedding. `cap`: thêm cặp âm tiết liền nhau vào BM25 ("học_sinh").
# %%
def tu(s, cap):
    w = re.findall(r"[\w.]*\w", s.lower()); return w + ([f"{a}_{b}" for a, b in zip(w, w[1:])] if cap else [])


class BM25:
    def __init__(self, ds, cap):
        self.cap, self.dem = cap, [Counter(tu(d, cap)) for d in ds]; self.dai = np.array([sum(c.values()) for c in self.dem]); self.dao = {}
        for i, c in enumerate(self.dem):
            for w, n in c.items(): self.dao.setdefault(w, []).append((i, n))

    def __call__(self, q):
        s, n = np.zeros(len(self.dem)), len(self.dem)
        for w in set(tu(q, self.cap)):
            ds = self.dao.get(w, []); idf = math.log(1 + (n - len(ds) + .5) / (len(ds) + .5))
            for i, tf in ds: s[i] += idf * tf * 2.5 / (tf + 1.5 * (.25 + .75 * self.dai[i] / self.dai.mean()))
        return s


B = {(td, cap): BM25(day_du if td else tran, cap) for td in (False, True) for cap in (False, True)}


def hang(s): return np.argsort(np.argsort(-s, kind="stable"))


def tim(j, bat):  # điểm của mọi đoạn cho câu thứ j, với tập thành phần đang bật
    td, s = "tieu_de" in bat, np.zeros(len(DOAN))
    if "chu" in bat: s += 1 / (61 + hang(B[td, "cap" in bat](CAU[j][0])))
    if "nghia" in bat: s += 1 / (61 + hang(V[td] @ Q[j]))
    return s


def do(bat):  # nghịch đảo thứ hạng của bài đúng đầu tiên, tính theo bài
    ra = []
    for j, (_, dung, _) in enumerate(CAU):
        bai = list(dict.fromkeys(DOAN[i]["bai"] for i in np.argsort(-tim(j, bat), kind="stable"))); ra.append(1 / (min(bai.index(d) for d in dung) + 1))
    return np.array(ra)


LOAI = np.array([l for _, _, l in CAU]); DU = {"tieu_de", "chu", "nghia", "cap"}
print(f"{'cấu hình':34}{'MRR':>6}{'từ khác':>9}{'từ khóa':>9}{'5 bài đầu':>11}")
for ten, bat in (("chỉ nghĩa, đoạn trần", {"nghia"}), ("chỉ chữ, đoạn trần", {"chu"}), ("chỉ nghĩa, có tiêu đề", {"nghia", "tieu_de"}), ("chỉ chữ, có tiêu đề", {"chu", "tieu_de"}), ("đủ cả bốn", DU)):
    m = do(bat); print(f"{ten:34}{m.mean():6.2f}{m[LOAI == 'từ khác'].mean():9.2f}{m[LOAI == 'từ khóa'].mean():9.2f}{(m >= 1 / 5).mean():11.0%}")
# %% [markdown]
# ## 4. Bảng bỏ thử
# Bật đủ, tắt từng thứ. `mất` dương nghĩa là thứ đó có ích. Khoảng tin cậy 95% bằng paired bootstrap: chứa số 0 thì chưa kết luận được.
# %%
goc, r = do(DU), np.random.default_rng(0); idx = r.integers(0, len(CAU), (4000, len(CAU)))
for k in ("tieu_de", "nghia", "chu", "cap"):
    d = goc - do(DU - {k} if k != "chu" else DU - {"chu", "cap"}); a, b = np.percentile(d[idx].mean(1), [2.5, 97.5])
    print(f"tắt {k:8} mất {d.mean():+.3f}   [{a:+.3f}, {b:+.3f}]   {'đáng giữ' if a > 0 else 'có hại' if b < 0 else 'chưa rõ'}")
# %% [markdown]
# 40 câu hỏi cho khoảng tin cậy rộng. Thứ nào "chưa rõ" thì có hai lựa chọn thật thà: thêm câu hỏi, hoặc bỏ nó đi cho gọn.
#
# ## 5. Khâu viết: có bám tài liệu không?
# Mỗi câu: tìm 4 đoạn, trả lời, rồi nhờ model tách câu trả lời thành từng ý và phán xét từng ý với tài liệu. Người chấm cũng là model nhỏ, nên phần cuối cùng là **bạn tự đọc**.
# %%
def goi(prompt, schema=None, toi_da=220):
    r = requests.post(f"{URL}/api/chat", json={"model": MODEL, "messages": [{"role": "user", "content": prompt}], "stream": False, "options": {"temperature": 0, "seed": 0, "num_predict": toi_da, "num_ctx": 6000}} | ({"format": schema} if schema else {}), timeout=900)
    r.raise_for_status(); return r.json()["message"]["content"].strip()


def tra_loi(cau, k=4):
    s = 1 / (61 + hang(B[True, True](cau))) + 1 / (61 + hang(V[True] @ nhung([cau])[0]))
    ds = [DOAN[i] for i in np.argsort(-s)[:k]]; tl = "\n\n".join(f"[{i}] {d['ten']}, {d['muc']}\n{d['chu']}" for i, d in enumerate(ds, 1))
    return tl, goi(f"Chỉ dùng tài liệu dưới đây, trả lời câu hỏi bằng tiếng Việt trong 2 câu. Tài liệu không có thông tin thì viết đúng một câu: Tài liệu không nói.\n\n{tl}\n\nCâu hỏi: {cau}")


Y = {"type": "object", "properties": {"y": {"type": "array", "items": {"type": "string"}, "maxItems": 5}}, "required": ["y"]}
P = {"type": "object", "properties": {"co_trong_tai_lieu": {"type": "boolean"}}, "required": ["co_trong_tai_lieu"]}
HOI = ["Vì sao tìm kiếm nhị phân cần dãy đã sắp xếp?", "Dropout làm gì lúc train và lúc dùng thật?", "KV cache tiết kiệm cái gì?", "LoRA train những tham số nào?", "Cầu dao trong hệ thống agent hoạt động thế nào?", "RRF ghép hai danh sách ra sao?", "Vì sao phải chia tập validation?", "Khóa chống trùng dùng để làm gì?"]
bam = []
for c in HOI:
    tl, chu = tra_loi(c); ys = json.loads(goi(f"Tách câu sau thành các ý ngắn, mỗi ý một khẳng định đứng riêng được.\n\n{chu}", Y))["y"] or [chu]
    ok = [json.loads(goi(f"Tài liệu:\n{tl}\n\nKhẳng định: {y}\n\nTài liệu có nói đúng điều này không?", P, 20))["co_trong_tai_lieu"] for y in ys]; bam.append(np.mean(ok))
    print(f"HỎI  {c}\nĐÁP  {chu}"); [print(f"     {'có ' if o else 'KHÔNG'} | {y}") for y, o in zip(ys, ok)]; print()
print(f"bám nguồn trung bình {np.mean(bam):.0%} trên {len(HOI)} câu")
# %% [markdown]
# ## 6. Có biết nói "không có" không?
# %%
tc = 0
for c in KHONG_CO:
    _, chu = tra_loi(c); t = "tài liệu không nói" in chu.lower(); tc += t; print(f"{'từ chối' if t else 'TRẢ LỜI BỪA':12} {c}   →   {chu[:110]}")
print(f"\ntừ chối đúng {tc}/{len(KHONG_CO)}")
# %% [markdown]
# ## Tự làm
# 1. Đọc lại phần 5 và tự chấm từng ý. Người chấm model nhỏ sai bao nhiêu? Đó là độ tin của con số "bám nguồn".
# 2. Thêm 20 câu hỏi của bạn vào `NGHIA`, chạy lại phần 4. Khoảng tin cậy hẹp lại bao nhiêu?
# 3. Thêm thành phần thứ năm: nhờ model viết 2 cách hỏi khác rồi ghép bằng RRF. Có đáng tiền không?
