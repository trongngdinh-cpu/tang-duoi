from nghien_cuu.trich_dan import cau, kiem

D = {"https://a.vn/pho": "Phở xuất hiện vào đầu thế kỷ 20, ở miền Bắc.\nNước dùng ninh từ xương bò.", "https://b.vn/x": "Không liên quan."}


def test_trich_dung():
    r = kiem('Phở ra đời khoảng trăm năm trước: "xuất hiện vào đầu thế kỷ 20" [https://a.vn/pho]. Nước dùng: “Ninh từ  xương bò” [https://a.vn/pho].', D)
    assert r == {"nguon_la": [], "trich_sai": [], "khong_nguon": [], "tot": 2}


def test_bia_nguon():
    r = kiem('Có từ năm 1900: "xuất hiện" [https://bia.vn/1].', D); assert r["nguon_la"] == ["https://bia.vn/1"] and r["tot"] == 0


def test_bia_cau_trich():
    r = kiem('Phở có từ thế kỷ 15: "xuất hiện từ thế kỷ 15" [https://a.vn/pho]. Đúng câu nhưng sai trang: "ninh từ xương bò" [https://b.vn/x]. Không có đoạn trích nào [https://a.vn/pho].', D); assert len(r["trich_sai"]) == 3


def test_khang_dinh_khong_nguon():
    r = kiem("Tóm lại như sau.\nMón này có 47 biến thể.\nMọi người ở khắp nơi trên thế giới đều rất yêu thích nó.", D); assert len(r["khong_nguon"]) == 2


def test_tach_cau():
    assert cau("A b. C [https://x.vn/a.b?c=1]. F!\n\n- G") == ["A b.", "C [https://x.vn/a.b?c=1].", "F!", "- G"]
    assert cau('A: "một. Hai." [u]. B') == ['A: "một. Hai." [u].', "B"], "dấu chấm trong ngoặc kép không kết thúc câu"
