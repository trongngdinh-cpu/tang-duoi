import numpy as np
from sklearn.metrics import average_precision_score, f1_score, precision_score, recall_score, roc_auc_score
def bao_cao(y, p, nguong=0.5):
    du_doan = (np.asarray(p) >= nguong).astype(int)  #: Cắt ngưỡng: từ xác suất ra 0 hoặc 1.
    return {
        "precision": precision_score(y, du_doan, zero_division=0),  #: `zero_division=0`: không báo cái nào thì mẫu số bằng 0, quy ước là 0 và không cảnh báo.
        "recall": recall_score(y, du_doan, zero_division=0),
        "f1": f1_score(y, du_doan, zero_division=0),
        "auc": roc_auc_score(y, p),  #: AUC đo cách **xếp thứ tự**, nên phải đưa xác suất gốc. Đưa nhãn 0/1 vào vẫn chạy, chỉ là ra con số sai.
        "ap": average_precision_score(y, p),
    }
