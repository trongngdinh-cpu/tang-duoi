def noi(trung, do_dai, truoc=1, sau=1):
    khoang = sorted((t, max(0, i - truoc), min(do_dai[t] - 1, i + sau), d) for t, i, d in trung)
    ra = []
    for t, a, b, d in khoang:
        if ra and ra[-1][0] == t and a <= ra[-1][2] + 1:
            _, x, y, e = ra[-1]
            ra[-1] = t, x, max(y, b), max(e, d)
        else:
            ra.append((t, a, b, d))
    return sorted(ra, key=lambda x: (-x[3], x[0], x[1]))
