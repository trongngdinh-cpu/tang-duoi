import pandas as pd

def lam_sach(df):
    df = df.drop_duplicates("ma", keep="last").copy()  #: Cùng mã thì giữ dòng cuối, tức bản mới nhất. `.copy()` để không sửa bảng của người gọi.
    tuoi = df["tuoi"].where(df["tuoi"].between(0, 120))  #: `where` giữ giá trị thỏa điều kiện, còn lại thành ô thiếu. Tuổi 999 biến thành "không biết".
    df["thieu_tuoi"] = tuoi.isna()  #: Ghi nhớ chỗ nào từng thiếu **trước khi** điền, vì "thiếu" cũng là thông tin.
    df["tuoi"] = tuoi.fillna(tuoi.median())  #: Điền trung vị, không điền trung bình, vì trung bình dễ bị số lạ kéo lệch.
    df["thanh_pho"] = df["thanh_pho"].astype("object").map(lambda t: t.strip().title() if isinstance(t, str) else "Không rõ")  #: Chữ thì dọn dấu cách và viết hoa, còn lại là "Không rõ".
    return df.dropna(subset=["chi_tieu"]).reset_index(drop=True)  #: Thiếu chi tiêu thì bỏ dòng. `reset_index` đánh số lại từ 0 cho liền mạch.
