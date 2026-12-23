"""python -m chay_gpt.main "trăm năm" --dai 200 --nhiet 0.7"""
import argparse
import time
from pathlib import Path

from .mo_hinh import GPT
from .nap import nap
from .viet import viet

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("dau"); p.add_argument("--dai", type=int, default=200); p.add_argument("--nhiet", type=float, default=0.8); p.add_argument("--hat", type=int, default=0); p.add_argument("--mo-hinh", type=Path, default=Path("mo-hinh/kieu.json"))
    a = p.parse_args(); m, t = GPT(nap(a.mo_hinh)), time.perf_counter(); print(a.dau, end="")
    for c in viet(m, a.dau, a.dai, a.nhiet, hat=a.hat): print(c, end="", flush=True)
    print(f"\n\n{a.dai / (time.perf_counter() - t):.0f} token mỗi giây")
