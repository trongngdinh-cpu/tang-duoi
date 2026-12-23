import numpy as np

def du_doan(C, L, C_moi):
    doc, chan = np.polyfit(np.log(C), np.log(L), 1)
    return round(float(-doc), 4), round(float(np.exp(chan + doc * np.log(C_moi))), 4)
