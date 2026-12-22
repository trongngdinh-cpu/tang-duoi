import pandas as pd

def giu_chan(don):
    dau = don.groupby("khach")["thang"].transform("min")
    b = don.assign(dau=dau, k=don["thang"] - dau).pivot_table(index="dau", columns="k", values="khach", aggfunc="nunique", fill_value=0)
    return b.div(b[0], axis=0)
