import re

def lam_sach(trang, mep=2, nguong=0.6):
    trang = [[d.strip() for d in t if d.strip()] for t in trang]  #: Bỏ dòng trống và khoảng trắng thừa.
    dang = lambda d: re.sub(r"\d+", "#", d).lower()  #: Thay mọi con số bằng `#`, để "Trang 3" và "Trang 4" được coi là cùng một dòng.
    o_mep = lambda i, n: i < mep or i >= n - mep  #: Chỉ nghi ngờ vài dòng đầu và vài dòng cuối trang.
    dem = {}
    for t in trang:
        for d in {dang(d) for i, d in enumerate(t) if o_mep(i, len(t))}:
            dem[d] = dem.get(d, 0) + 1  #: Mỗi trang đếm một lần cho mỗi dạng dòng.
    khung = {d for d, n in dem.items() if len(trang) >= 3 and n >= nguong * len(trang)}  #: Lặp ở đa số trang thì là khung. Tài liệu dưới 3 trang thì chưa đủ căn cứ.
    muc = re.compile(r"(điều|chương|mục|phần)\s+\w+|\d+[.)]|[a-zđ]\)|[-•*]\s", re.I)  #: Những dòng mở đầu một mục mới thì không được nối vào dòng trước.
    ra = []
    for so, t in enumerate(trang, 1):
        for i, d in enumerate(t):
            if o_mep(i, len(t)) and dang(d) in khung:  #: Bỏ dòng khung.
                continue
            if ra and ra[-1][0][-1] not in ".:!?;" and not muc.match(d):  #: Dòng trước chưa kết câu và dòng này không mở mục mới: chúng là một câu bị ngắt.
                cu, tr = ra[-1]
                if re.search(r"[^\W\d_]-$", cu) and d[0].islower():  #: Từ bị ngắt bằng dấu gạch nối ở cuối dòng thì dính liền lại.
                    ra[-1] = cu[:-1] + d, tr
                else:
                    ra[-1] = f"{cu} {d}", tr
            else:
                ra.append((d, so))  #: Còn lại là một đoạn mới, nhớ số trang để sau này trích dẫn.
    return ra
