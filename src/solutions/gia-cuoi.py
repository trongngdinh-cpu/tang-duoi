def phan_tram(x, p):  #: Hàm phụ: lấy p phần trăm của x. Viết một lần, dùng hai lần.
    return x * p / 100
def gia_cuoi(gia, giam, thue):
    sau_giam = gia - phan_tram(gia, giam)  #: Giảm giá tính trên giá gốc.
    return round(sau_giam + phan_tram(sau_giam, thue))  #: Thuế tính trên giá **đã giảm**. Chỉ làm tròn đúng một lần ở cuối, vì làm tròn giữa chừng là cộng dồn sai số.
