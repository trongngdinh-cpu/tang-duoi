import re
import unicodedata

def chuan_hoa(s):
    s = re.sub("[\u200b\ufeff]", "", unicodedata.normalize("NFC", s).lower())  #: `NFC` đưa chữ có dấu về cùng một cách ghi. "ế" có thể được lưu bằng 1 hoặc 3 ký hiệu, nhìn giống nhau nhưng so sánh thì khác. Hai ký tự vô hình cũng bị xóa.
    return re.findall(r"\d+(?:[.,]\d+)*|[^\W\d_]+", s)  #: Số thì giữ nguyên cả dấu chấm, dấu phẩy bên trong. Còn lại lấy các dãy chữ cái liền nhau.
