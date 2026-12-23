"""Kho phải sống sót qua mất điện ở bất kỳ lúc nào."""
import random
import shutil
import subprocess
import sys
import time

from kho_ben.kho import Kho


def test_dat_lay_xoa_va_mo_lai(tmp_path):
    k = Kho(tmp_path)
    k.dat("tên", b"Lan"); k.dat("b", b""); k.dat("tên", b"Nam"); k.dat("c", b"x")
    assert k.xoa("c") and not k.xoa("c") and k.lay("c") is None
    k.dong()
    m = Kho(tmp_path)
    assert m.lay("tên") == b"Nam" and m.lay("b") == b"" and m.khoa() == ["b", "tên"]


def test_cat_duoi_o_moi_vi_tri(tmp_path):
    """Mất điện lúc đang ghi: mở lại phải ra đúng trạng thái sau một thao tác nào đó, không bao giờ ra thứ chưa từng có."""
    r, k, trang_thai, d = random.Random(0), Kho(tmp_path / "a", dong_bo=False), [{}], {}
    for _ in range(30):
        ten = r.choice("abc")
        if r.random() < 0.3:
            k.xoa(ten); d.pop(ten, None)
        else:
            d[ten] = bytes(r.randrange(256) for _ in range(r.randrange(6))); k.dat(ten, d[ten])
        trang_thai.append(dict(d))
    k.dong()
    goc = (tmp_path / "a/du_lieu.log").read_bytes()
    truoc = 0
    for n in range(len(goc) + 1):
        shutil.rmtree(tmp_path / "b", ignore_errors=True); (tmp_path / "b").mkdir()
        (tmp_path / "b/du_lieu.log").write_bytes(goc[:n])
        m = Kho(tmp_path / "b", dong_bo=False)
        co = {x: m.lay(x) for x in m.khoa()}
        i = next(i for i in range(truoc, len(trang_thai)) if trang_thai[i] == co)
        truoc = i
        m.dat("moi", b"!"); m.dong()
        m = Kho(tmp_path / "b", dong_bo=False)
        assert {x: m.lay(x) for x in m.khoa()} == co | {"moi": b"!"}, "ghi tiếp sau khi cắt đuôi phải đọc lại được"
        m.dong()


def test_don_rac_lam_file_nho_lai(tmp_path):
    k = Kho(tmp_path, dong_bo=False)
    for i in range(300):
        k.dat("a", b"x" * 100); k.dat(f"k{i % 5}", str(i).encode())
    truoc = k.so_lieu()
    k.don()
    sau = k.so_lieu()
    assert sau["byte_file"] == sau["byte_song"] == truoc["byte_song"] < truoc["byte_file"] / 50
    assert k.lay("k4") == b"299" and (tmp_path / "du_lieu.log").stat().st_size == sau["byte_file"]
    k.dat("z", b"1"); k.dong()
    assert Kho(tmp_path).lay("z") == b"1"


def test_chet_giua_luc_don(tmp_path):
    k = Kho(tmp_path); k.dat("a", b"1"); k.dong()
    (tmp_path / "du_lieu.tam").write_bytes(b"dang ghi do")
    m = Kho(tmp_path)
    assert m.lay("a") == b"1" and not (tmp_path / "du_lieu.tam").exists()


def test_giet_tien_trinh_giua_chung(tmp_path):
    """Thứ đã báo là ghi xong thì phải còn, dù tiến trình bị giết không báo trước."""
    ma = f"from kho_ben.kho import Kho\nk = Kho({str(tmp_path)!r})\nfor i in range(10**6): k.dat(f'k{{i}}', str(i).encode()); print(i, flush=True)"
    p = subprocess.Popen([sys.executable, "-c", ma], stdout=subprocess.PIPE, text=True)
    cuoi = -1
    dau = time.time()
    while time.time() - dau < 1 or cuoi < 5:
        cuoi = int(p.stdout.readline())
    p.kill(); p.wait()
    k = Kho(tmp_path)
    assert all(k.lay(f"k{i}") == str(i).encode() for i in range(cuoi + 1))
