"""Dòng lệnh, dùng được trong CI: thoát mã 1 khi bị chặn, mã 2 khi bộ ca hỏng.

    python -m cham_diem.main chay bo.jsonl goi:gian_don --ten v1 --ra v1.json --lan 3
    python -m cham_diem.main so v1.json v2.json --bao-cao bao-cao.md
"""
import argparse
import asyncio
import importlib
import json
import sys
from pathlib import Path

from .bo import doc
from .chay import chay, dat
from .so import bao_cao, so


def main(doi_so=None) -> int:
    p = argparse.ArgumentParser(); con = p.add_subparsers(dest="viec", required=True)
    c = con.add_parser("chay"); c.add_argument("bo"); c.add_argument("he_thong", help="module:hàm"); c.add_argument("--ten", required=True); c.add_argument("--ra", required=True); c.add_argument("--lan", type=int, default=1); c.add_argument("--kho", default="kho-dem.json")
    s = con.add_parser("so"); s.add_argument("cu"); s.add_argument("moi"); s.add_argument("--cho-phep", type=float, default=0.02); s.add_argument("--bao-cao")
    a = p.parse_args(doi_so); J = lambda f: json.loads(Path(f).read_text(encoding="utf-8"))
    try:
        if a.viec == "chay":
            sys.path.insert(0, "."); m, f = a.he_thong.split(":"); kho = J(a.kho) if Path(a.kho).exists() else {}
            kq = asyncio.run(chay(getattr(importlib.import_module(m), f), a.ten, doc(a.bo), a.lan, kho=kho))
            Path(a.kho).write_text(json.dumps(kho, ensure_ascii=False), encoding="utf-8"); Path(a.ra).write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"{a.ten}: đạt {sum(dat(x) for x in kq['ca'].values()) / len(kq['ca']):.0%} trên {len(kq['ca'])} ca"); return 0
        moi = J(a.moi); k = so(J(a.cu), moi, a.cho_phep); b = bao_cao(k, moi); print(b)
        if a.bao_cao:
            Path(a.bao_cao).write_text(b, encoding="utf-8")
        return 1 if k["chan"] else 0
    except ValueError as e:
        print(f"không chạy được:\n{e}", file=sys.stderr); return 2


if __name__ == "__main__":
    sys.exit(main())
