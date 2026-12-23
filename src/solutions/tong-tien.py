def tong_tien(gia, so_luong, ship):  #: Ba tham số là ba chỗ trống. Máy chấm sẽ điền số vào khi gọi hàm.
    tien_hang = gia * so_luong  #: Đặt tên cho kết quả giữa chừng để đọc lại là hiểu ngay.
    return tien_hang + ship  #: Ship nằm ngoài phép nhân nên chỉ được cộng một lần. `return` đưa kết quả cho người gọi.
