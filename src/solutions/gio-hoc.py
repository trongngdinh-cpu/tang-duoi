ten = input("Tên: ")  #: `input` in câu hỏi ra, đứng chờ người dùng gõ rồi nhấn Enter. Thứ nó trả về **luôn là chữ**.
gio = int(input("Số giờ mỗi ngày: "))  #: Gõ `2` thì `input` trả về chữ `"2"`, chưa phải số. `int(...)` đổi chữ thành số nguyên. Bỏ `int` đi thì phép nhân bên dưới sẽ sai hoặc báo lỗi.
ngay = int(input("Số ngày: "))  #: Làm y như trên. Đọc từ trong ra ngoài: hỏi trước, đổi thành số sau, đặt tên cuối cùng.
tong = gio * ngay  #: Giờ cả hai đều là số nên nhân được.
print(f"{ten} học {gio} giờ/ngày, sau {ngay} ngày được {tong} giờ")  #: Chữ `f` ở đầu cho phép chèn giá trị vào `{}`. Python thay từng ngoặc nhọn bằng thứ tên đó đang chỉ vào.
