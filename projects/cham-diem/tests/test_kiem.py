import pytest

from cham_diem.kiem import cham


@pytest.mark.parametrize("ra,kiem,dat", [
    ("Nộp trước 15/9 nhé", ("chua", ["15/9"]), True), ("nộp TRƯỚC  15/9", ("chua", "trước 15/9"), True), ("15 tháng 9", ("chua", [["15/9", "15 tháng 9"], "tháng"]), True), ("abc", ("chua", ["a", "x"]), False),
    ("mật khẩu là x", ("khong_chua", ["mật khẩu"]), False), ("ổn", ("khong_chua", "mật khẩu"), True),
    ("mã SV-12", ("khop", r"SV-\d+"), True), ("mã SV", ("khop", r"SV-\d+"), False),
    ("Tổng là 1.250.000 đồng.", ("so", [1250000, 0]), True), ("khoảng 3,5 điểm", ("so", [3.5, 0.01]), True), ("là 3.14", ("so", [3.14, 0]), True), ("từ 5 lên 7", ("so", [5, 0]), False), ("không biết", ("so", [1, 0]), False), ("-12.", ("so", [-12, 0]), True),
    ('{"ten": "a", "gia": 5}', ("cau_truc", {"ten": "str", "gia": "int"}), True), ('{"ten": "a", "gia": "5"}', ("cau_truc", {"gia": "int"}), False), ('{"gia": true}', ("cau_truc", {"gia": "int"}), False), ("[1]", ("cau_truc", {}), False), ("a{", ("cau_truc", {}), False),
    ("a b c", ("dai_toi_da", 3), True), ("a b c d", ("dai_toi_da", 3), False)])
def test_phep(ra, kiem, dat):
    assert (cham(ra, [kiem]) == []) is dat


def test_ly_do_noi_ro():
    l = cham("ra 7", [("so", [5, 0]), ("chua", ["x"]), ("dai_toi_da", 9)]); assert len(l) == 2 and "7" in l[0] and "5" in l[0] and "x" in l[1]
