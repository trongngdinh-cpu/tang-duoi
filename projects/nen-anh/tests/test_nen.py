import numpy as np
import pytest

from nen_anh.anh import doc_pgm, ghi_pgm
from nen_anh.nen import chon_k, giai, nen, psnr


def canh(cao=120, rong=160):
    """Một 'bức ảnh' có mặt trời, chân trời và ít hạt nhiễu."""
    y, x = np.mgrid[:cao, :rong]
    a = 60 + 100 * y / cao + 90 * np.exp(-((x - 110) ** 2 + (y - 40) ** 2) / 300) + 25 * np.sin(x / 9) * (y > 70)
    return np.clip(a + np.random.default_rng(0).normal(0, 3, a.shape), 0, 255).astype(np.uint8)


def test_pgm_di_ve():
    a = canh(7, 9)
    np.testing.assert_array_equal(doc_pgm(ghi_pgm(a)), a)
    np.testing.assert_array_equal(doc_pgm(b"P5 # GIMP\n# hai dong\n2 1 255\n\x0a\x20"), [[10, 32]])
    for hong in (b"P2\n1 1\n255\n5", b"P5\n9 9\n255\nabc", b"", b"P5\n1 1\n65535\nab"):
        with pytest.raises(ValueError):
            doc_pgm(hong)


def test_nen_nho_ma_van_ro():
    a = canh()
    b = nen(a, 12); c = giai(b)
    assert len(b) < a.size * 0.2 and c.shape == a.shape and c.dtype == np.uint8
    assert psnr(a, c) > 33, f"PSNR {psnr(a, c):.1f}"
    assert psnr(a, giai(nen(a, 3))) < psnr(a, giai(nen(a, 6))) < psnr(a, c)


def test_anh_mot_mau_va_anh_mot_hang():
    a = np.full((5, 8), 77, np.uint8); np.testing.assert_array_equal(giai(nen(a, 3)), a)
    a = np.arange(0, 250, 10, dtype=np.uint8)[None]; assert np.abs(giai(nen(a, 5)).astype(int) - a).max() <= 1


def test_chon_k():
    S = np.array([10.0, 5, 1, 0.1])
    assert [chon_k(S, g) for g in (0.5, 0.79, 0.99, 1.0)] == [1, 1, 2, 4] and chon_k(np.zeros(3), 0.9) == 1


def test_file_hong():
    b = nen(canh(20, 20), 4)
    for x in (b"", b[:-1], b"XXXX" + b[4:]):
        with pytest.raises(ValueError):
            giai(x)
