import math
import statistics

def cong(cau_hinh, cu, moi):
    def xet(t, h):
        m = moi.get(t)
        if not m:
            return "không có dữ liệu"
        if h["loai"] == "cam":
            hong = sorted((i for i, d in m.items() if d < 1), key=str)
            if not hong:
                return ""
            return f"hỏng {len(hong)} ca: " + ", ".join(map(str, hong[:3])) + (", ..." if len(hong) > 3 else "")
        chung = [i for i in m if i in cu.get(t, {})]
        if not chung:
            return "không có dữ liệu"
        a, b = [cu[t][i] for i in chung], [m[i] for i in chung]
        ta, tb = sum(a) / len(a), sum(b) / len(b)
        if h["loai"] == "tran":
            return f"tăng {tb / ta - 1:.0%}" if tb > ta * (1 + h["toi_da"]) + 1e-9 else ""
        hieu = [y - x for x, y in zip(a, b)]
        se = statistics.stdev(hieu) / math.sqrt(len(hieu)) if len(hieu) > 1 else 0
        if tb - ta + 1.64 * se < -h["cho_phep"] - 1e-9:
            return f"tụt {(ta - tb) * 100:.1f} điểm"
        if tb < h.get("san", 0) - 1e-9:
            return f"dưới sàn {h['san']:.0%}"
        return ""

    dong = [(t, "chặn" if l else "qua", l) for t, h in cau_hinh.items() for l in [xet(t, h)]]
    return all(d[1] == "qua" for d in dong), dong
