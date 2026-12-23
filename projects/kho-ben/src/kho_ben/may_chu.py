"""Giao thức theo dòng, giá trị có độ dài đi trước nên chứa được mọi byte, kể cả xuống dòng."""
import asyncio
import sys

from .kho import Kho

TOI_DA = 1_000_000


async def phuc_vu(kho: Kho, doc: asyncio.StreamReader, ghi: asyncio.StreamWriter) -> None:
    try:
        while dong := await doc.readline():
            if not dong.endswith(b"\n"):
                break
            match dong.decode("utf-8", "replace").split():
                case ["DAT", khoa, dai] if dai.isdigit() and int(dai) <= TOI_DA:
                    than = await doc.readexactly(int(dai) + 1)
                    kho.dat(khoa, than[:-1])
                    ghi.write(b"OK\n")
                case ["DAT", *_]:
                    ghi.write(b"LOI do dai\n")
                    break  # không biết giá trị dài bao nhiêu thì không đọc tiếp được nữa
                case ["LAY", khoa]:
                    v = kho.lay(khoa)
                    ghi.write(b"KHONG\n" if v is None else b"CO %d\n%s\n" % (len(v), v))
                case ["XOA", khoa]:
                    ghi.write(b"OK\n" if kho.xoa(khoa) else b"KHONG\n")
                case ["KHOA"]:
                    ds = "".join(k + "\n" for k in kho.khoa()).encode()
                    ghi.write(b"CO %d\n%s\n" % (len(ds), ds))
                case ["THOAT"]:
                    break
                case _:
                    ghi.write(b"LOI lenh\n")
            await ghi.drain()
        await ghi.drain()
    except (asyncio.IncompleteReadError, ConnectionError):
        pass
    finally:
        ghi.close()


async def main(thu_muc: str, cong: int = 7000) -> None:
    kho = Kho(thu_muc)
    may = await asyncio.start_server(lambda d, g: phuc_vu(kho, d, g), "127.0.0.1", cong)
    print(f"đang nghe ở 127.0.0.1:{cong}", flush=True)
    async with may:
        await may.serve_forever()


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 7000))
