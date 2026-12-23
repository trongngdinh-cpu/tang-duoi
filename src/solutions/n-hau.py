def dem_cach(n):
    cot, tong, hieu = set(), set(), set()  #: Ba set thay cho việc dò cả bàn cờ. Các ô trên cùng một đường chéo có cùng `h + c` hoặc cùng `h - c`.

    def dat(h):
        if h == n:
            return 1
        dem = 0
        for c in range(n):
            if c in cot or h + c in tong or h - c in hieu:  #: Đụng một trong ba là bỏ ngay, không đi tiếp vào nhánh đó.
                continue
            cot.add(c); tong.add(h + c); hieu.add(h - c)
            dem += dat(h + 1)
            cot.remove(c); tong.remove(h + c); hieu.remove(h - c)  #: Nhấc quân hậu lên rồi mới thử cột kế tiếp.
        return dem

    return dat(0)
