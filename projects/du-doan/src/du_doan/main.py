"""python -m du_doan.main nha.csv --dich gia: ra mo_hinh.joblib và the.md"""
import argparse
from pathlib import Path

import joblib

from .danh_gia import bang, chon, du_doan_cheo
from .du_lieu import cot_ma, doc, loai, nghi_ro_ri
from .mo_hinh import tao


def the(ten_dich, y, b, tot, bo, nghi, so_cot) -> str:
    dong = "\n".join(f"| {r['mô hình']} | {r['sai số']:.4g} | {r['giảm']:+.4g} | {r['từ']:+.4g} tới {r['tới']:+.4g} | {'có' if r['hơn mốc'] else 'chưa rõ'} |" for _, r in b.iterrows())
    ket = f"Dùng **{tot}**." if tot != b.iloc[0]["mô hình"] else "**Không mô hình nào hơn được cách đoán bừa theo trung bình. Đừng đem dùng.**"
    return f"""# Dự đoán `{ten_dich}`

{len(y)} dòng, {so_cot} cột. {ket}

| Mô hình | Sai số | Giảm so với mốc | Khoảng 95% | Hơn mốc? |
|---|---|---|---|---|
{dong}

## Cảnh báo

- Cột bị bỏ vì là mã số: {', '.join(bo) or 'không có'}
- Cột nghi rò rỉ, cần hỏi lại nó được ghi lúc nào: {', '.join(nghi) or 'không có'}
- Con số trên đo bằng cross-validation trên chính bảng này. Dữ liệu tương lai khác đi thì con số cũng khác.
"""


def chay(file, dich: str, ra: Path) -> dict:
    X, y = doc(file, dich)
    l = loai(y)
    bo = cot_ma(X); X = X.drop(columns=bo)
    nghi = nghi_ro_ri(X, y)
    if l == "phan-lop":
        y = (y == sorted(y.unique())[1]).astype(int)
    mh = tao(X, l)
    p = du_doan_cheo(mh, X, y, l)
    b = bang(y, p, l); tot = chon(b, y, p, l)
    ra = Path(ra); ra.mkdir(parents=True, exist_ok=True)
    joblib.dump(mh[tot].fit(X, y), ra / "mo_hinh.joblib")
    (ra / "the.md").write_text(the(dich, y, b, tot, bo, nghi, X.shape[1]), encoding="utf-8")
    return {"bang": b, "chon": tot, "bo": bo, "nghi": nghi}


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("file"); a.add_argument("--dich", required=True); a.add_argument("--ra", default="ra")
    x = a.parse_args(); kq = chay(x.file, x.dich, x.ra); print((Path(x.ra) / "the.md").read_text(encoding="utf-8"))
