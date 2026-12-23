import numpy as np

def du_doan(C, L, C_moi):
    doc, chan = np.polyfit(np.log(C), np.log(L), 1)  #: Lấy log cả hai trục thì luật lũy thừa thành đường thẳng.
    return round(float(-doc), 4), round(float(np.exp(chan + doc * np.log(C_moi))), 4)  #: Kéo dài đường thẳng. Dự đoán này chỉ đáng tin khi model lớn được train giống như các model nhỏ.
