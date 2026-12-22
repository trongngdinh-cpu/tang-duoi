import numpy as np

def do(du_doan, that):
    tb = du_doan.mean(axis=0)
    return float(((tb - that) ** 2).mean()), float(du_doan.var(axis=0).mean()), float(((du_doan - that) ** 2).mean())
