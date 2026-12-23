def chi_phi(vao, ra, gia_vao, gia_ra, luot):
    return round(luot * (vao * gia_vao + ra * gia_ra) / 1_000_000, 2)  #: Giá tính theo một triệu token, đầu vào và đầu ra có giá riêng. Đầu ra thường đắt hơn vài lần.
