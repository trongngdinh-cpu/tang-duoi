def sua(bao, nguoi, may):
    tot = [m for n, m in zip(nguoi, may) if n]
    xau = [m for n, m in zip(nguoi, may) if not n]
    if not tot or not xau:
        raise ValueError("bộ có nhãn phải có cả câu đạt và câu không đạt")
    nhay, nham = sum(tot) / len(tot), sum(xau) / len(xau)  #: Giám khảo bắt đúng bao nhiêu câu tốt, và cho qua nhầm bao nhiêu câu xấu.
    if nhay <= nham:
        raise ValueError("giám khảo không hơn tung đồng xu")
    return round(min(1.0, max(0.0, (bao - nham) / (nhay - nham))), 4)  #: Con số giám khảo báo đã lẫn cả hai loại nhầm. Giải ngược ra tỉ lệ thật.
