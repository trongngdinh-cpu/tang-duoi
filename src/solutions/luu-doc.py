import json  #: Cần cho cả đọc và ghi.


def mo(ten, mac_dinh):
    try:  #: Cứ thử mở luôn. Hỏi "file có không" rồi mới mở thì giữa hai việc đó file có thể vừa bị xóa.
        with open(ten, encoding="utf-8") as f:  #: Mở để đọc.
            return json.load(f)  #: Đọc được thì trả về ngay.
    except FileNotFoundError:  #: Chưa có file: đây là lần chạy đầu tiên, tạo mới là đúng.
        with open(ten, "w", encoding="utf-8") as f:  #: Chế độ `"w"` tạo file nếu chưa có.
            json.dump(mac_dinh, f, ensure_ascii=False)  #: `dump` không có chữ s: ghi thẳng vào file, khỏi qua chuỗi trung gian.
        return mac_dinh  #: Trả về đúng thứ vừa ghi.
    except json.JSONDecodeError:  #: File **có** nhưng nội dung hỏng. Không ghi đè, vì trong đó có thể còn dữ liệu cứu được. Hai loại lỗi, hai cách xử lý khác nhau.
        return mac_dinh
