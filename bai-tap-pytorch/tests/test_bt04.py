import torch
from bt04_du_lieu import DuLieuCau, gom, trung_binh_co_mat_na
from torch.utils.data import DataLoader

BANG = {"phim": 2, "hay": 3, "dở": 4, "quá": 5}


def test_dataset():
    d = DuLieuCau(["Phim HAY quá", "dở"], [1, 0], BANG)
    assert len(d) == 2
    x, y = d[0]
    assert x.tolist() == [2, 3, 5] and x.dtype == torch.long and y == 1


def test_tu_la():
    assert DuLieuCau(["phim lạ"], [0], BANG)[0][0].tolist() == [2, 1]


def test_gom_dem_ben_phai():
    ids, m, y = gom([(torch.tensor([2, 3, 5]), 1), (torch.tensor([4]), 0)])
    assert ids.tolist() == [[2, 3, 5], [4, 0, 0]]
    assert m.dtype == torch.bool and m.tolist() == [[True] * 3, [True, False, False]]
    assert y.tolist() == [1, 0] and y.dtype == torch.long


def test_dung_voi_dataloader():
    d = DuLieuCau(["phim hay", "dở", "phim dở quá quá", "hay"], [1, 0, 0, 1], BANG)
    b = list(DataLoader(d, batch_size=2, collate_fn=gom))
    assert [tuple(x[0].shape) for x in b] == [(2, 2), (2, 4)], "mỗi batch chỉ đệm tới câu dài nhất của chính nó"


def test_trung_binh_bo_qua_dem():
    v = torch.tensor([[[1.0, 2.0], [3.0, 4.0], [99.0, 99.0]]])
    assert trung_binh_co_mat_na(v, torch.tensor([[True, True, False]])).tolist() == [[2.0, 3.0]]


def test_cau_rong_khong_ra_nan():
    r = trung_binh_co_mat_na(torch.randn(1, 3, 4), torch.zeros(1, 3, dtype=torch.bool))
    assert torch.equal(r, torch.zeros(1, 4)), f"ra {r}"


def test_dem_them_khong_doi_ket_qua():
    v = torch.randn(1, 2, 8)
    a = trung_binh_co_mat_na(v, torch.ones(1, 2, dtype=torch.bool))
    dai = torch.cat([v, torch.randn(1, 5, 8)], 1)
    b = trung_binh_co_mat_na(dai, torch.tensor([[True] * 2 + [False] * 5]))
    assert torch.allclose(a, b), "câu ngắn nằm trong batch có câu dài thì ra vector khác: lỗi này rất hay gặp và không báo gì"
