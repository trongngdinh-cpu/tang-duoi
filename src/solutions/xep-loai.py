def xep_loai(diem):
    if not 0 <= diem <= 10:  #: `0 <= diem <= 10` hỏi "có nằm trong khoảng không", `not` đảo lại. Loại đầu vào vô lý ra **trước tiên**, phần dưới khỏi phải lo.
        return None  #: `None` nghĩa là "không có câu trả lời". Trả về chữ như `"lỗi"` thì người gọi dễ tưởng đó là một loại điểm.
    if diem >= 8:  #: Mốc cao hỏi trước. Đảo thứ tự thì ai từ 5 trở lên cũng thành "đạt".
        return "giỏi"
    if diem >= 6.5:  #: Tới đây chắc chắn điểm nhỏ hơn 8, vì nếu không hàm đã thoát rồi.
        return "khá"
    if diem >= 5:  #: Cùng cách nghĩ.
        return "đạt"
    return "học lại"  #: Trường hợp còn lại. Không cần `else`.
