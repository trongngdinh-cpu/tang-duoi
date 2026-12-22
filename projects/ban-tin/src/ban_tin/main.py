"""Ghép các phần lại. Chạy: python -m ban_tin.main --chu-de AI LLM Python"""
import argparse
import asyncio
import time
from datetime import date
from pathlib import Path

import httpx

from .kho import doc, ghi
from .loi import gop, loc, ra_markdown, xep_hang
from .mang import lay_top, tao_lay


async def chay(chu_de: list[str], so_bai: int, diem: int, thu_muc: Path) -> Path:
    async with httpx.AsyncClient(timeout=10) as client:
        moi = await lay_top(tao_lay(client), so_bai)
    thu_muc.mkdir(parents=True, exist_ok=True)
    kho = thu_muc / "tin.jsonl"
    tat_ca = gop(doc(kho), moi)
    ghi(kho, tat_ca)
    hom_nay = date.today().isoformat()
    file = thu_muc / f"{hom_nay}.md"
    file.write_text(ra_markdown(xep_hang(loc(moi, chu_de, diem), time.time())[:20], hom_nay), encoding="utf-8")
    return file


def main() -> None:
    p = argparse.ArgumentParser(description="Bản tin công nghệ mỗi ngày")
    p.add_argument("--chu-de", nargs="*", default=["AI", "LLM", "Python"])
    p.add_argument("--so-bai", type=int, default=200)
    p.add_argument("--diem", type=int, default=20)
    p.add_argument("--thu-muc", type=Path, default=Path("ban_tin_ra"))
    a = p.parse_args()
    print("Đã ghi", asyncio.run(chay(a.chu_de, a.so_bai, a.diem, a.thu_muc)))


if __name__ == "__main__":
    main()
