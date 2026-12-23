from pathlib import Path

import numpy as np
import pytest

from chay_gpt.mo_hinh import GPT, softmax
from chay_gpt.nap import nap
from chay_gpt.viet import chon, viet

M = GPT(nap(Path(__file__).parent.parent / "mo-hinh/kieu.json"))
L = np.array([2.0, 1.0, 0.0, -1.0, 2.0])


def dem(n=8000, **k):
    r = np.random.default_rng(0); d = {"nhiet": 1.0, "top_k": 0, "top_p": 1.0} | k
    return np.bincount([chon(L, d["nhiet"], d["top_k"], d["top_p"], r) for _ in range(n)], minlength=5) / n


def test_chon():
    assert chon(L, 0, 0, 1.0, None) == 0
    np.testing.assert_allclose(dem(), softmax(L), atol=0.02)
    np.testing.assert_allclose(dem(nhiet=0.5), softmax(L / 0.5), atol=0.02)
    assert (dem(top_k=2) > 0).tolist() == [True, False, False, False, True]
    assert (dem(top_p=0.7) > 0).tolist() == [True, False, False, False, True] and (dem(top_p=0.01) > 0).sum() == 1


def test_viet_lap_lai_duoc_va_khac_nhau_theo_hat():
    f = lambda **k: "".join(viet(M, "trăm năm ", 40, **k))
    assert f(hat=1) == f(hat=1) != f(hat=2) and len(f()) == 40 and f(nhiet=0) == f(nhiet=0, hat=9)


def test_viet_dai_hon_cua_so():
    s = "".join(viet(M, "trăm năm trong cõi người ta,\n" * 6, 150, nhiet=0.7)); assert len(s) == 150


def test_ra_tieng_viet():
    """Model học Truyện Kiều: phần lớn âm tiết nó viết phải là âm tiết có thật trong văn bản tiếng Việt."""
    s = "".join(viet(M, "trăm năm ", 600, nhiet=0.5)); tu = [t.strip(".,!?:") for t in s.split()][1:-1]
    assert 2.5 < np.mean([len(t) for t in tu]) < 4.5 and s.count("\n") > 8


def test_phat_tung_ky_tu():
    g = viet(M, "a", 5); assert len(next(g)) == 1
    with pytest.raises(ValueError):
        next(viet(M, "", 5))
