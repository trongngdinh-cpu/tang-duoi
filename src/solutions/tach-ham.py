def doc_diem(chu):  #: Nhận **nội dung**, không nhận tên file. Nhờ vậy test bằng một chuỗi là đủ.
    diem = {}
    for dong in chu.split("\n"):
        if dong.strip():  #: Dòng chỉ có dấu cách cũng bị coi là trống.
            ten, d = dong.split()  #: Cắt ở khoảng trắng rồi tách ra hai tên.
            diem[ten] = float(d)
    return diem


def tom_tat(diem):  #: Nhận dict, **trả về** chuỗi, không in.
    if not diem:  #: Không ai thì chia cho 0 ở dòng dưới, nên xử lý trước.
        return "Chưa có điểm nào"
    tb = sum(diem.values()) / len(diem)  #: Trung bình.
    cao = max(diem, key=diem.get)  #: `max` đi qua các tên, nhưng so bằng `diem.get(tên)`, tức là điểm. Kết quả là **tên** người cao nhất.
    return f"{len(diem)} người, trung bình {tb:.2f}, cao nhất {cao}"


def chay(ten_file):  #: Phần vỏ: mở file, gọi hai hàm lõi, in. Hết.
    with open(ten_file, encoding="utf-8") as f:
        print(tom_tat(doc_diem(f.read())))
