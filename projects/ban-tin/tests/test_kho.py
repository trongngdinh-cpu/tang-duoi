"""Phần lưu trữ. tmp_path là thư mục tạm do pytest tạo rồi tự dọn."""
from ban_tin.kho import doc, ghi
from ban_tin.loi import Bai

A = Bai(id=1, tieu_de="Tiếng Việt có dấu", link="https://a.vn", diem=3, luc=9)


def test_ghi_roi_doc_lai_y_nguyen(tmp_path):
    f = tmp_path / "tin.jsonl"
    ghi(f, [A])
    assert doc(f) == [A]
    assert "Tiếng Việt" in f.read_text(encoding="utf-8")


def test_chua_co_file_thi_ra_list_rong(tmp_path):
    assert doc(tmp_path / "khong_co.jsonl") == []


def test_dong_hong_bi_bo_qua_dong_tot_van_giu(tmp_path):
    f = tmp_path / "tin.jsonl"
    ghi(f, [A])
    with open(f, "a", encoding="utf-8") as h:
        h.write('{"id": 2, "tieu_de"\n\n{"id": 3}\n')
    assert doc(f) == [A]


def test_ghi_hong_giua_chung_khong_lam_mat_file_cu(tmp_path):
    f = tmp_path / "tin.jsonl"
    ghi(f, [A])
    try:
        ghi(f, [A, object()])
    except Exception:
        pass
    assert doc(f) == [A]
