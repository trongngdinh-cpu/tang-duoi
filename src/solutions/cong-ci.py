import math
import statistics

def cong(cau_hinh, cu, moi):
    def xet(t, h):
        m = moi.get(t)
        if not m:  #: Không có số liệu thì **không cho qua**. Im lặng không phải là đạt.
            return "không có dữ liệu"
        if h["loai"] == "cam":  #: Loại tuyệt đối: hỏng một ca là chặn, và chỉ rõ ca nào.
            hong = sorted((i for i, d in m.items() if d < 1), key=str)
            if not hong:
                return ""
            return f"hỏng {len(hong)} ca: " + ", ".join(map(str, hong[:3])) + (", ..." if len(hong) > 3 else "")
        chung = [i for i in m if i in cu.get(t, {})]  #: Chỉ so những ca có ở cả hai bản.
        if not chung:
            return "không có dữ liệu"
        a, b = [cu[t][i] for i in chung], [m[i] for i in chung]
        ta, tb = sum(a) / len(a), sum(b) / len(b)
        if h["loai"] == "tran":  #: Loại ngân sách: tiền, thời gian không được tăng quá mức.
            return f"tăng {tb / ta - 1:.0%}" if tb > ta * (1 + h["toi_da"]) + 1e-9 else ""
        hieu = [y - x for x, y in zip(a, b)]  #: So theo cặp, từng ca một.
        se = statistics.stdev(hieu) / math.sqrt(len(hieu)) if len(hieu) > 1 else 0
        if tb - ta + 1.64 * se < -h["cho_phep"] - 1e-9:  #: Tệ đi quá mức cho phép, kể cả khi tính lạc quan.
            return f"tụt {(ta - tb) * 100:.1f} điểm"
        if tb < h.get("san", 0) - 1e-9:  #: Có thêm một mức sàn, để không bị tụt từng chút một qua nhiều lần sửa.
            return f"dưới sàn {h['san']:.0%}"
        return ""

    dong = [(t, "chặn" if l else "qua", l) for t, h in cau_hinh.items() for l in [xet(t, h)]]
    return all(d[1] == "qua" for d in dong), dong  #: Mọi tiêu chí đều qua thì cả pull request mới qua.
