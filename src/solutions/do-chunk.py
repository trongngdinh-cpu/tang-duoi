def do(doan, mau, tim, k=3):
    tap = [set(range(a, b)) for a, b in doan]
    tong = dict.fromkeys(("recall", "precision", "iou", "tron", "tran"), 0.0)
    for hoi, khuc in mau:
        dung = set().union(*(range(a, b) for a, b in khuc))  #: Đo theo **ký tự**, không theo đoạn, nên các cách cắt khác nhau vẫn so được với nhau.
        ids = tim(hoi, k)
        lay = set().union(*(tap[i] for i in ids))
        giao = len(lay & dung)
        tong["recall"] += giao / len(dung)
        tong["precision"] += giao / len(lay) if lay else 0
        tong["iou"] += giao / len(lay | dung)
        tong["tron"] += any(doan[i][0] <= a and b <= doan[i][1] for i in ids for a, b in khuc)  #: Có đoạn nào chứa trọn câu trả lời không.
        con = set(dung)
        for _ in range(k):
            i = max(range(len(tap)), key=lambda i: len(tap[i] & con))  #: Chọn k đoạn tốt nhất có thể. Đây là mức trần mà máy tìm giỏi nhất cũng chỉ đạt tới.
            con -= tap[i]
        tong["tran"] += 1 - len(con) / len(dung)
    return {t: round(v / len(mau), 3) for t, v in tong.items()}
