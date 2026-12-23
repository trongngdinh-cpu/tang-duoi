def nhieu_nhat(ds):
    truoc, nay = 0, 0
    for x in ds:
        truoc, nay = nay, max(nay, truoc + x)  #: Ở mỗi nhà có hai lựa chọn: bỏ qua và giữ kết quả cũ, hoặc lấy nhà này cộng với kết quả của hai nhà trước. Chỉ cần nhớ hai số.
    return nay
