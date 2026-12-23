"""Máy chủ thật trên một cổng ngẫu nhiên của chính máy bạn."""
import asyncio

from kho_ben.kho import Kho
from kho_ben.may_chu import phuc_vu


def chay(tmp_path, viec):
    async def main():
        kho = Kho(tmp_path, dong_bo=False)
        may = await asyncio.start_server(lambda d, g: phuc_vu(kho, d, g), "127.0.0.1", 0)
        async with may:
            return await viec(lambda: asyncio.open_connection("127.0.0.1", may.sockets[0].getsockname()[1]))
    return asyncio.run(asyncio.wait_for(main(), 20))


def test_noi_chuyen_co_ban(tmp_path):
    async def viec(noi):
        d, g = await noi()
        g.write("DAT tên 9\nLan\nNam\n!\nLAY tên\nLAY khac\nKHOA\nXOA tên\nXOA tên\nHA\nTHOAT\n".encode())
        return await d.read()
    assert chay(tmp_path, viec).decode() == "OK\nCO 9\nLan\nNam\n!\nKHONG\nCO 5\ntên\n\nOK\nKHONG\nLOI lenh\n"


def test_byte_toi_nho_giot(tmp_path):
    async def viec(noi):
        d, g = await noi()
        for b in b"DAT a 3\nxyz\nLAY a\nTHOAT\n":
            g.write(bytes([b])); await g.drain(); await asyncio.sleep(0)
        return await d.read()
    assert chay(tmp_path, viec) == b"OK\nCO 3\nxyz\n"


def test_do_dai_bay_va_bo_di_giua_chung(tmp_path):
    async def viec(noi):
        ra = []
        for cau in (b"DAT a -1\n", b"DAT a 99999999\n", b"DAT a\n"):
            d, g = await noi(); g.write(cau); ra.append(await d.read())
        d, g = await noi(); g.write(b"DAT a 10\nabc"); g.write_eof(); await d.read()
        d, g = await noi(); g.write(b"LAY a\nTHOAT\n"); ra.append(await d.read())
        return ra
    assert chay(tmp_path, viec) == [b"LOI do dai\n"] * 3 + [b"KHONG\n"]


def test_nhieu_khach_cung_luc(tmp_path):
    async def viec(noi):
        async def mot(i):
            d, g = await noi()
            for j in range(20):
                g.write(b"DAT k%d 2\n%02d\n" % (i, j)); await g.drain(); assert await d.readline() == b"OK\n"
            g.write(b"LAY k%d\nTHOAT\n" % i); return await d.read()
        return await asyncio.gather(*(mot(i) for i in range(50)))
    assert chay(tmp_path, viec) == [b"CO 2\n19\n"] * 50
