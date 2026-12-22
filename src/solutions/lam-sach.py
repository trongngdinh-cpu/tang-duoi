import pandas as pd

def lam_sach(df):
    df = df.drop_duplicates("ma", keep="last").copy()
    tuoi = df["tuoi"].where(df["tuoi"].between(0, 120))
    df["thieu_tuoi"] = tuoi.isna()
    df["tuoi"] = tuoi.fillna(tuoi.median())
    df["thanh_pho"] = df["thanh_pho"].astype("object").map(lambda t: t.strip().title() if isinstance(t, str) else "Không rõ")
    return df.dropna(subset=["chi_tieu"]).reset_index(drop=True)
