import joblib
import numpy as np
import pandas as pd

from du_doan.main import chay


def test_tu_dau_toi_cuoi(tmp_path):
    r = np.random.default_rng(0); n = 400
    df = pd.DataFrame({"ma_kh": range(n), "tuoi": r.integers(18, 70, n), "vung": r.choice(["bắc", "nam"], n)})
    df["mua"] = np.where(r.random(n) < 1 / (1 + np.exp(-(df["tuoi"] - 45) / 6)), "có", "không"); df.to_csv(tmp_path / "a.csv", index=False)
    kq = chay(tmp_path / "a.csv", "mua", tmp_path / "ra")
    assert kq["bo"] == ["ma_kh"] and kq["nghi"] == [] and kq["chon"] != "mốc"
    the = (tmp_path / "ra/the.md").read_text(encoding="utf-8"); assert "ma_kh" in the and "95%" in the and kq["chon"] in the
    m = joblib.load(tmp_path / "ra/mo_hinh.joblib")
    p = m.predict_proba(pd.DataFrame({"tuoi": [20, 68], "vung": ["bắc", "tây"]}))[:, 1]; assert p[0] != p[1]


def test_du_lieu_rac_thi_the_phai_noi_thang(tmp_path):
    r = np.random.default_rng(5); pd.DataFrame({"a": r.normal(size=150), "y": r.normal(size=150)}).to_csv(tmp_path / "a.csv", index=False)
    assert chay(tmp_path / "a.csv", "y", tmp_path)["chon"] == "mốc" and "Đừng đem dùng" in (tmp_path / "the.md").read_text(encoding="utf-8")
