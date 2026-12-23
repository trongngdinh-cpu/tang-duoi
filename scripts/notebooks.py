"""Dựng notebook từ file .py trong notebooks/ rồi chạy thật từng ô.

    python scripts/notebooks.py            # chạy mọi notebook, ghi .ipynb kèm kết quả
    python scripts/notebooks.py cnn rnn    # chỉ chạy vài cái
    python scripts/notebooks.py --kiem     # chạy lại nhưng không ghi, dùng trên CI
    python scripts/notebooks.py --llm      # chỉ các notebook llm-*, cần Ollama. GitHub Actions chạy rồi tự đẩy kết quả lên
    python scripts/notebooks.py --khung    # chỉ dựng .ipynb cho cái nào chưa có, không chạy

Trong file .py: `# %%` mở một ô code, `# %% [markdown]` mở một ô chữ (mỗi dòng bắt đầu bằng "# ").
"""
import re
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient

GOC = Path(__file__).parent.parent / "notebooks"


def dung(file: Path) -> nbformat.NotebookNode:
    nb = nbformat.v4.new_notebook(metadata={"kernelspec": {"name": "python3", "display_name": "Python 3", "language": "python"}, "language_info": {"name": "python"}, "colab": {"provenance": []}})
    for i, phan in enumerate(re.split(r"^# %%", file.read_text(encoding="utf8"), flags=re.M)[1:]):
        loai, _, than = phan.partition("\n")
        if "[markdown]" in loai:
            o = nbformat.v4.new_markdown_cell(re.sub(r"^# ?", "", than.strip("\n"), flags=re.M))
        else:
            o = nbformat.v4.new_code_cell(than.strip("\n"))
        o["id"] = f"o{i}"  # tên cố định để git không báo đổi mỗi lần dựng
        nb.cells.append(o)
    return nb


def main() -> int:
    ten = [a for a in sys.argv[1:] if not a.startswith("--")]
    hong = 0
    for f in sorted(GOC.glob("*.py")):
        if (ten and f.stem not in ten) or (not ten and f.stem.startswith("llm-") != ("--llm" in sys.argv) and "--khung" not in sys.argv):
            continue
        nb, t = dung(f), time.time()
        if "--khung" in sys.argv:
            if not f.with_suffix(".ipynb").exists():
                nbformat.write(nb, f.with_suffix(".ipynb"))
            continue
        try:
            NotebookClient(nb, timeout=1800, kernel_name="python3", coalesce_streams=True).execute(cwd=str(GOC))
        except Exception as e:  # noqa: BLE001  báo hết các notebook hỏng thay vì dừng ở cái đầu
            hong += 1
            print(f"HỎNG {f.stem}: {str(e)[-1500:]}")
            continue
        for c in nb.cells:
            c.metadata.pop("execution", None)
        if "--kiem" not in sys.argv:
            nbformat.write(nb, f.with_suffix(".ipynb"))
        print(f"{f.stem}: {len(nb.cells)} ô, {time.time() - t:.0f} giây")
    return hong


if __name__ == "__main__":
    sys.exit(main())
