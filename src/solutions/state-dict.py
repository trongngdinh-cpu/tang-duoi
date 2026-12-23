def phang(cay, dau=""):
    ra = {}
    for k, v in cay.items():
        ra |= phang(v, f"{dau}{k}.") if isinstance(v, dict) else {dau + k: v}  #: Đi vào từng tầng, ghép tên lại bằng dấu chấm. Vì vậy tên trong file trông như `block.0.weight`.
    return ra

def nap(mo_hinh, file):
    m = phang(mo_hinh)
    if file and all(k.startswith("module.") for k in file) and not all(k.startswith("module.") for k in m):  #: Lưu từ mô hình chạy nhiều GPU thì tên nào cũng có thêm `module.` ở đầu.
        file = {k.removeprefix("module."): v for k, v in file.items()}
    return sorted(m.keys() - file.keys()), sorted(file.keys() - m.keys()), sorted(k for k in m.keys() & file.keys() if m[k] != file[k])  #: Ba loại lệch: thiếu, thừa, sai shape. Nạp mà không xem ba danh sách này thì có thể đang chạy một phần trọng số ngẫu nhiên.
