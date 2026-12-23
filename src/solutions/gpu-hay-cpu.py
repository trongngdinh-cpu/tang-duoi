def nguong(cpu, gpu, chep, khoi_dong):
    loi = cpu - gpu - chep  #: Mỗi phần tử lên GPU thì lời được bấy nhiêu, đã trừ công chép.
    return khoi_dong // loi + 1 if loi > 0 else None  #: Tìm n nhỏ nhất để phần lời vượt chi phí khởi động. Lời không dương thì nhiều dữ liệu cỡ nào cũng vô ích.
