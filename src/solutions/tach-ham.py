def doc_diem(chu):
    diem = {}
    for dong in chu.split("\n"):
        if dong.strip():
            ten, d = dong.split()
            diem[ten] = float(d)
    return diem


def tom_tat(diem):
    if not diem:
        return "Chưa có điểm nào"
    tb = sum(diem.values()) / len(diem)
    cao = max(diem, key=diem.get)
    return f"{len(diem)} người, trung bình {tb:.2f}, cao nhất {cao}"


def chay(ten_file):
    with open(ten_file, encoding="utf-8") as f:
        print(tom_tat(doc_diem(f.read())))
