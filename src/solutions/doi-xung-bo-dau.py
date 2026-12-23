def doi_xung(s):
    trai, phai = 0, len(s) - 1  #: Hai con trỏ ở hai đầu chuỗi.
    while trai < phai:  #: Gặp nhau thì dừng. Chữ ở chính giữa không cần so với ai.
        if not s[trai].isalnum():  #: Không phải chữ hay số thì bỏ qua, và chỉ dời **một** con trỏ.
            trai += 1
        elif not s[phai].isalnum():  #: Tương tự cho đầu bên kia.
            phai -= 1
        elif s[trai].lower() != s[phai].lower():  #: Hai đầu đều là chữ mà khác nhau: kết luận ngay.
            return False
        else:
            trai, phai = trai + 1, phai - 1  #: Khớp thì cả hai cùng tiến vào.
    return True  #: Đi hết mà không cặp nào lệch.
