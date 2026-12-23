def gop(ds):
    ra = []
    for dau, cuoi in sorted(ds):  #: Xếp theo điểm đầu. Đây là phần tốn O(n log n), phần quét chỉ O(n).
        if ra and dau <= ra[-1][1]:  #: Chạm vào khoảng đang mở.
            ra[-1][1] = max(ra[-1][1], cuoi)  #: `max` để phòng khoảng nằm trọn bên trong.
        else:
            ra.append([dau, cuoi])  #: Không chạm: khoảng cũ đã xong, mở khoảng mới.
    return ra
