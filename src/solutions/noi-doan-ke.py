def noi(trung, do_dai, truoc=1, sau=1):
    khoang = sorted((t, max(0, i - truoc), min(do_dai[t] - 1, i + sau), d) for t, i, d in trung)  #: Mở rộng mỗi đoạn sang hai bên, không vượt quá đầu và cuối tài liệu.
    ra = []
    for t, a, b, d in khoang:
        if ra and ra[-1][0] == t and a <= ra[-1][2] + 1:  #: Hai khoảng chạm nhau hoặc liền nhau thì gộp lại, để model không đọc trùng.
            _, x, y, e = ra[-1]
            ra[-1] = t, x, max(y, b), max(e, d)  #: Điểm của khoảng gộp là điểm cao nhất trong đó.
        else:
            ra.append((t, a, b, d))
    return sorted(ra, key=lambda x: (-x[3], x[0], x[1]))
