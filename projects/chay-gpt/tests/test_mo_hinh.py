"""Kết quả phải khớp với bản PyTorch từng con số một."""
import json
import time
from pathlib import Path

import numpy as np
import pytest

from chay_gpt.mo_hinh import GPT
from chay_gpt.nap import nap

THU_MUC = Path(__file__).parent.parent / "mo-hinh"
D, MAU = nap(THU_MUC / "kieu.json"), json.loads((THU_MUC / "mau.json").read_text(encoding="utf-8"))
M = GPT(D)


def test_nap():
    assert D["w"]["tu.weight"].shape == (len(D["bang"]), 96) and D["w"]["tu.weight"].dtype == np.float32
    assert sum(x.size for x in D["w"].values()) > 300_000
    assert M.giai_ma(M.ma_hoa("trăm năm")) == "trăm năm"
    with pytest.raises(ValueError, match="Z"):
        M.ma_hoa("aZ")


def test_khop_voi_pytorch():
    L = M.chay(M.ma_hoa(MAU["cau"]))
    assert L.shape == (len(MAU["cau"]), len(D["bang"]))
    np.testing.assert_allclose(L[-1], MAU["logits"], atol=2e-3)


def test_khong_nhin_truoc():
    a, b = M.ma_hoa("trăm năm trong cõi"), M.ma_hoa("trăm năm trong ta ")
    np.testing.assert_allclose(M.chay(a)[:15], M.chay(b)[:15], atol=1e-4)


@pytest.mark.parametrize("cat", [[1] * 20, [7, 1, 12], [20]])
def test_cache_cho_cung_ket_qua(cat):
    ids, cache, ra, i = M.ma_hoa("trăm năm trong cõi người ta"[:20]), [], [], 0
    for n in cat:
        ra.append(M.chay(ids[i:i + n], cache)); i += n
    np.testing.assert_allclose(np.concatenate(ra), M.chay(ids), atol=1e-3)


def test_cache_nhanh_hon():
    ids = M.ma_hoa("trăm năm trong cõi người ta,\n" * 3)[:80]
    M.chay(ids)
    t = time.perf_counter(); [M.chay(ids[:i]) for i in range(1, 81)]; cham = time.perf_counter() - t
    c = []; t = time.perf_counter(); [M.chay([i], c) for i in ids]; nhanh = time.perf_counter() - t
    assert nhanh < cham / 1.5, f"có cache {nhanh:.3f} giây, không có {cham:.3f} giây"


def test_qua_dai():
    with pytest.raises(ValueError):
        M.chay([0] * (M.T + 1))
    c = []; M.chay([0] * M.T, c)
    with pytest.raises(ValueError):
        M.chay([0], c)
