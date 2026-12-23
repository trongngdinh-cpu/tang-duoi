def sap(ds):
    if len(ds) < 2:  #: Trường hợp dừng: không có gì hoặc một phần tử thì đã xếp sẵn.
        return ds[:]  #: Trả về bản sao, để hàm không bao giờ đưa ra chính list của người gọi.
    giua = len(ds) // 2  #: Cắt đôi.
    a, b = sap(ds[:giua]), sap(ds[giua:])  #: Tin rằng hai lời gọi này trả về hai nửa đã xếp.
    ra, i, j = [], 0, 0  #: Kết quả và hai con trỏ.
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:  #: Dùng `<=` để khi bằng nhau thì lấy bên trái. Viết `<` thì mất tính ổn định.
            ra.append(a[i])
            i += 1
        else:
            ra.append(b[j])
            j += 1
    return ra + a[i:] + b[j:]  #: Một bên đã hết, phần còn lại của bên kia đã xếp sẵn nên nối thẳng vào.
