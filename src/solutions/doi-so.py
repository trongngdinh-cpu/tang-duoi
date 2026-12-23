def doi(s, mac_dinh=0):
    try:  #: Cứ thử đổi. Kiểm tra trước bằng tay ("có phải toàn chữ số không?") sẽ quên số âm, dấu cách, và nhiều thứ khác.
        return int(s)  #: Đổi được thì trả về luôn.
    except (ValueError, TypeError):  #: Hai loại lỗi khác nhau: `int("abc")` ra `ValueError`, còn `int(None)` ra `TypeError`. Đặt trong ngoặc tròn để bắt cả hai. Viết `except:` trống thì bắt luôn cả lỗi gõ sai tên biến, và bug bị giấu đi.
        return mac_dinh  #: Người gọi quyết định giá trị thay thế, hàm không tự bịa.
