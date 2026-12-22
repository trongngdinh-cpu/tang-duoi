def xep_hang(diem):
    return sorted(diem, key=lambda ten: (-diem[ten], ten))
