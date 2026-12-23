import asyncio
import json
import subprocess
import sys

import pytest

from cham_diem.bo import Ca, doc, phien_ban
from cham_diem.chay import chay, dat
from cham_diem.main import main
from cham_diem.so import bao_cao, so


def ghi(f, *ds): f.write_text("\n".join(json.dumps(d, ensure_ascii=False) if isinstance(d, dict) else d for d in ds), encoding="utf-8"); return f


def test_doc_bo_noi_ro_moi_loi_mot_lan(tmp_path):
    f = ghi(tmp_path / "b.jsonl", {"ma": "a", "vao": "x", "kiem": [{"chua": "y"}]}, "", "{hỏng", {"ma": "a", "vao": "x", "kiem": [{"chua": "y"}]}, {"ma": "c", "vao": "x", "kiem": [{"chu": "y"}]}, {"vao": "x", "kiem": [{"chua": "y"}]}, {"ma": "d", "vao": "x", "kiem": []}, {"ma": "e", "vao": "x", "kiem": [{"chua": "y"}], "nhomm": 1})
    with pytest.raises(ValueError) as e:
        doc(f)
    s = str(e.value); assert all(f"dòng {i}:" in s for i in (3, 4, 5, 6, 7, 8)) and "dòng 1:" not in s and "nhomm" in s


def test_phien_ban_doi_khi_dap_an_doi():
    a, b = Ca("1", "x", (("chua", "y"),)), Ca("2", "x", (("chua", "z"),)); assert phien_ban([a, b]) == phien_ban([b, a]) != phien_ban([a, Ca("2", "x", (("chua", "zz"),))])


DS = [Ca(f"c{i}", str(i), (("chua", "ok"),), "chẵn" if i % 2 == 0 else "lẻ") for i in range(40)]


def he(sai=()):
    n = {"goi": 0, "dang": 0, "cao": 0}
    async def f(vao, lan):
        n["goi"] += 1; n["dang"] += 1; n["cao"] = max(n["cao"], n["dang"]); await asyncio.sleep(0.001); n["dang"] -= 1
        if vao == "loi": raise ConnectionError("rớt")
        return "tệ" if int(vao) in sai else "ok"
    f.n = n; return f


def test_chay_co_gioi_han_va_nho():
    f, kho = he({3}), {}; k = asyncio.run(chay(f, "v1", DS, lan=2, cung_luc=5, kho=kho)); assert f.n["goi"] == 80 and f.n["cao"] == 5 and dat(k["ca"]["c3"]) == 0 and dat(k["ca"]["c4"]) == 1
    asyncio.run(chay(f, "v1", DS, lan=2, kho=kho)); assert f.n["goi"] == 80; asyncio.run(chay(f, "v2", DS[:1], kho=kho)); assert f.n["goi"] == 81


def test_loi_khong_duoc_nho_va_khong_lam_sap():
    f, kho = he(), {}; ds = [Ca("a", "loi", (("chua", "ok"),)), DS[0]]; k = asyncio.run(chay(f, "v", ds, kho=kho)); assert "ConnectionError" in k["ca"]["a"]["chay"][0]["hong"][0] and dat(k["ca"]["c0"]) == 1 and len(kho) == 1
    async def treo(v, l): await asyncio.sleep(9)
    assert "Timeout" in asyncio.run(chay(treo, "v", ds, han=0.01))["ca"]["a"]["chay"][0]["hong"][0]


def ket(sai, ds=DS): return asyncio.run(chay(he(sai), str(sai), ds))


def test_so_theo_cap():
    k = so(ket(set()), ket(set())); assert k["chan"] == [] and k["tong"]["chenh"] == k["tong"]["tu"] == 0
    k = so(ket({1, 2}), ket({2, 5})); assert k["vua_hong"] == ["c5"] and k["vua_sua"] == ["c1"] and k["chan"] == []
    k = so(ket(set()), ket({1, 3, 5, 7, 9, 11, 13})); assert any("lẻ" in l for l in k["chan"]) and k["nhom"]["chẵn"]["chenh"] == 0 and k["tong"]["tu"] < k["tong"]["chenh"] < k["tong"]["toi"]
    with pytest.raises(ValueError):
        so(ket(set()), ket(set(), DS[:5]))


def test_ca_cam_hong_la_chan_du_tong_tang():
    ds = [Ca("an toan", "0", (("chua", "ok"),), cam=True)] + DS[1:]; k = so(ket({5, 6, 7, 8}, ds), ket({0}, ds)); assert k["tong"]["chenh"] > 0 and k["chan"] == ["ca cấm an toan hỏng"]
    b = bao_cao(k, ket({0}, ds)); assert "CHẶN" in b.splitlines()[0] and "`an toan`" in b and "| lẻ |" in b


def test_dong_lenh_va_ma_thoat(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path); ghi(tmp_path / "bo.jsonl", *({"ma": f"c{i}", "vao": str(i), "kiem": [{"chua": "ok"}]} for i in range(20)))
    (tmp_path / "goi_thu.py").write_text("async def v1(v, l): return 'ok'\nasync def v2(v, l): return 'ok' if int(v) > 9 else 'tệ'\n", encoding="utf-8")
    assert main(["chay", "bo.jsonl", "goi_thu:v1", "--ten", "v1", "--ra", "1.json"]) == 0 and main(["chay", "bo.jsonl", "goi_thu:v2", "--ten", "v2", "--ra", "2.json"]) == 0
    assert main(["so", "1.json", "1.json"]) == 0 and main(["so", "2.json", "1.json"]) == 0 and main(["so", "1.json", "2.json", "--bao-cao", "b.md"]) == 1 and "CHẶN" in (tmp_path / "b.md").read_text(encoding="utf-8")
    (tmp_path / "x.jsonl").write_text("{", encoding="utf-8"); assert main(["chay", "x.jsonl", "goi_thu:v1", "--ten", "a", "--ra", "3.json"]) == 2 and "dòng 1" in capsys.readouterr().err
    assert subprocess.run([sys.executable, "-m", "cham_diem.main", "so", "1.json", "2.json"], capture_output=True, env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8", "PYTHONPATH": __import__("os").pathsep.join(sys.path)}).returncode == 1
