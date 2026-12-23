from collections import Counter

def bon_o(that, du_doan):
    c = Counter(zip(that, du_doan))  #: Đếm theo cặp (thật, đoán), nên bốn ô ra cùng một lượt.
    tp, fp, fn, tn = c[1, 1], c[0, 1], c[1, 0], c[0, 0]
    chia = lambda a, b: a / b if b else 0.0
    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn, "precision": chia(tp, tp + fp), "recall": chia(tp, tp + fn), "f1": chia(2 * tp, 2 * tp + fp + fn)}  #: Precision: trong những cái đã báo, bao nhiêu là đúng. Recall: trong những cái có thật, bắt được bao nhiêu.
