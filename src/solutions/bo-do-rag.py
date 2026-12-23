from collections import Counter

TU_CHOI = "Tài liệu không nói."

def do(mau, tach, ung_ho):
    ti_le = lambda ys, chu: sum(any(ung_ho(c, y) for c in chu) for y in ys) / len(ys) if ys else 1.0  #: Bao nhiêu phần các ý được ít nhất một đoạn ủng hộ. Không có ý nào thì coi như đạt.
    tb = lambda ds: round(sum(ds) / len(ds), 3) if ds else None  #: Trung bình, và `None` khi không có gì để tính. Trả về 0 thì người đọc tưởng là rất tệ.
    R, B, D, T, loi = [], [], [], [], Counter()
    for m in mau:
        tu_choi = m["tra_loi"] == TU_CHOI
        if m["dap_an"] is None:  #: Câu mà tài liệu không có đáp án: từ chối mới là đúng.
            T.append(tu_choi)
            loi["ok" if tu_choi else "bia"] += 1
            continue
        can = tach(m["dap_an"])
        r = ti_le(can, m["doan"])  #: Recall: đoạn lấy ra có đủ các ý của đáp án không.
        b = None if tu_choi else ti_le(tach(m["tra_loi"]), m["doan"])  #: Bám nguồn: các ý trong câu trả lời có trong đoạn không. Từ chối thì không tính.
        d = 0.0 if tu_choi else ti_le(can, [m["tra_loi"]])  #: Đúng: câu trả lời có đủ các ý của đáp án không.
        R.append(r)
        D.append(d)
        if b is not None:
            B.append(b)
        loi["ok" if d >= 0.8 else "tim" if r < 0.8 else "nhat" if tu_choi else "bia" if b < 0.8 else "khac"] += 1  #: Quy lỗi cho **khâu đầu tiên** bị hỏng: tìm, rồi nhát (có tài liệu mà vẫn từ chối), rồi bịa.
    return {"recall": tb(R), "bam": tb(B), "dung": tb(D), "tu_choi_dung": tb(T), "loi": dict(loi)}
