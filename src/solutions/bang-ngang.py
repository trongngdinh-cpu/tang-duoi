import pandas as pd

def giu_chan(don):
    dau = don.groupby("khach")["thang"].transform("min")  #: Tháng đầu tiên mỗi khách mua hàng, dán vào mọi dòng của người đó.
    b = don.assign(dau=dau, k=don["thang"] - dau).pivot_table(index="dau", columns="k", values="khach", aggfunc="nunique", fill_value=0)  #: Cột `k` là số tháng kể từ lần đầu. Mỗi ô đếm số khách **khác nhau**.
    return b.div(b[0], axis=0)  #: Chia cho số khách lúc ban đầu để ra tỉ lệ còn quay lại.
