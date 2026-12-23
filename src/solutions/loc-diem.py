def loc(sv, moc):
    return [ten.upper() for ten, diem in sv if diem >= moc]  #: Đọc theo thứ tự: nguồn là `sv`, mỗi món tách ra `ten` và `diem`. Điều kiện `diem >= moc` lọc bớt. Cuối cùng mới tới việc làm gì: lấy tên viết hoa. Thứ tự gốc được giữ vì ta đi từ đầu tới cuối.
