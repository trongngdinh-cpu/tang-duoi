"""python -m hoi_tai_lieu.main nap ghi-chu/ | hoi "câu hỏi" | do bo.jsonl. Cần Ollama với bge-m3 và một model chat."""
import os
import sys

import httpx

from .chi_muc import ChiMuc
from .do import do, doc_bo, hon
from .tim import Tim
from .tra_loi import tra_loi

URL, NHUNG, MODEL = os.environ.get("OLLAMA", "http://127.0.0.1:11434"), os.environ.get("NHUNG", "bge-m3"), os.environ.get("MODEL", "qwen2.5:3b")


def goi(duong, **than):
    r = httpx.post(URL + duong, json=than, timeout=600)
    r.raise_for_status()
    return r.json()


def nhung(ds): return goi("/api/embed", model=NHUNG, input=ds)["embeddings"]
def model(p): return goi("/api/chat", model=MODEL, messages=[{"role": "user", "content": p}], stream=False, options={"temperature": 0, "num_ctx": 8192})["message"]["content"]


if __name__ == "__main__":
    cm = ChiMuc("chi-muc.db", nhung, NHUNG)
    match sys.argv[1:]:
        case ["nap", thu_muc]:
            print(cm.cap_nhat(thu_muc))
        case ["hoi", *cau]:
            r = tra_loi(" ".join(cau), Tim(*cm.doc(), nhung), model); print(r["chu"], "\n\nNguồn:", *r["nguon"], sep="\n  "); r["loi"] and print("CẢNH BÁO:", r["loi"])
        case ["do", file]:
            t, bo = Tim(*cm.doc(), nhung), doc_bo(file); kq = {c: do(t, bo, c) for c in ("chu", "nghia", "ca hai")}
            for c, x in kq.items(): print(f"{c:8} recall@5 {x['recall']:.0%}  MRR {x['mrr']:.2f}  {x['theo_loai']}")
            for c in ("chu", "nghia"): print("cả hai hơn", c, "%.3f [%.3f, %.3f]" % hon(kq["ca hai"], kq[c]))
            print("trượt:", *kq["ca hai"]["truot"], sep="\n  ")
        case _:
            print(__doc__)
