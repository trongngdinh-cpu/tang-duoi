"""Một bản ghi phải tự biết mình còn nguyên hay không."""
from kho_ben.nhat_ky import doc_het, goi


def test_dong_goi_dung_dinh_dang():
    b = goi(b"ab", b"xyz")
    assert len(b) == 12 + 2 + 3 and b[4:8] == b"\0\0\0\2" and b[8:12] == b"\0\0\0\3" and b.endswith(b"abxyz")


def test_doc_lai_y_nguyen_ke_ca_xoa_va_rong():
    b = goi(b"a", b"1") + goi(b"a", None) + goi("khóa".encode(), b"")
    ghi, lanh = doc_het(b)
    assert [(k, v) for k, v, _ in ghi] == [(b"a", b"1"), (b"a", None), ("khóa".encode(), b"")]
    assert lanh == len(b) and b[ghi[0][2]:ghi[0][2] + 1] == b"1"


def test_cut_o_bat_ky_byte_nao_cung_giu_duoc_phan_truoc():
    a, b = goi(b"a", b"mot"), goi(b"b", b"hai")
    for n in range(len(b)):
        ghi, lanh = doc_het(a + b[:n])
        assert [k for k, _, _ in ghi] == [b"a"] and lanh == len(a)


def test_mot_bit_hong_la_phat_hien():
    a, b = goi(b"a", b"mot"), goi(b"b", b"hai")
    for i in range(len(b)):
        hong = bytearray(a + b)
        hong[len(a) + i] ^= 1
        assert [k for k, _, _ in doc_het(bytes(hong))[0]] == [b"a"], f"byte thứ {i}"
