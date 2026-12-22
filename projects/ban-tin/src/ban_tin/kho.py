"""Lưu tin đã lấy vào file JSONL, mỗi dòng một bài."""
import json
import os
from dataclasses import asdict
from pathlib import Path

from .loi import Bai


def doc(file: Path) -> list[Bai]:
    try:
        with open(file, encoding="utf-8") as f:
            dong = f.readlines()
    except FileNotFoundError:
        return []
    ra = []
    for d in dong:
        try:
            ra.append(Bai(**json.loads(d)))
        except (json.JSONDecodeError, TypeError):
            continue
    return ra


def ghi(file: Path, ds: list[Bai]) -> None:
    """Ghi ra file tạm rồi mới đổi tên. Hỏng giữa chừng thì file cũ vẫn nguyên."""
    tam = Path(f"{file}.tam")
    with open(tam, "w", encoding="utf-8") as f:
        for b in ds:
            f.write(json.dumps(asdict(b), ensure_ascii=False) + "\n")
    os.replace(tam, file)
