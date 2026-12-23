"""python -m nen_anh.main anh.pgm --k 20 40 80"""
import argparse
from pathlib import Path

from .anh import doc_pgm, ghi_pgm
from .nen import giai, nen, psnr


def main() -> None:
    p = argparse.ArgumentParser(); p.add_argument("anh", type=Path); p.add_argument("--k", type=int, nargs="+", default=[5, 20, 50])
    x = p.parse_args(); a = doc_pgm(x.anh.read_bytes())
    print(f"gốc {a.shape[1]}x{a.shape[0]}, {a.size} byte")
    for k in x.k:
        b = nen(a, k); c = giai(b)
        (x.anh.parent / f"{x.anh.stem}-{k}.pgm").write_bytes(ghi_pgm(c))
        print(f"k = {k:4}: {len(b):8} byte, còn {len(b) / a.size:6.1%}, PSNR {psnr(a, c):.1f} dB")


if __name__ == "__main__":
    main()
