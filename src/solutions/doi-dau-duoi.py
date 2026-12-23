def doi(ds):
    ds[0], ds[-1] = ds[-1], ds[0]  #: Vế trái là hai **ô** của list, nên đây là sửa chính món đồ. Nếu viết `ds = [...]` thì chỉ dời cái nhãn `ds` trong hàm, người gọi không thấy gì. Python đọc hết vế phải trước nên không cần biến tạm.
