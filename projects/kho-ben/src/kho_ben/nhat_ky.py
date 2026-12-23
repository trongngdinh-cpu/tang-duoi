"""Một bản ghi: CRC32 (4 byte) | dài khóa (4) | dài giá trị (4) | khóa | giá trị. Giá trị dài XOA nghĩa là đã xóa."""
import struct
import zlib

XOA = 0xFFFFFFFF
DAU = struct.Struct(">III")


def goi(khoa: bytes, gia_tri: bytes | None) -> bytes:
    than = struct.pack(">II", len(khoa), XOA if gia_tri is None else len(gia_tri)) + khoa + (gia_tri or b"")
    return struct.pack(">I", zlib.crc32(than)) + than


def doc_het(du_lieu: bytes) -> tuple[list[tuple[bytes, bytes | None, int]], int]:
    """Đọc tới bản ghi hỏng đầu tiên. Trả về các bản ghi (khóa, giá trị, vị trí của giá trị) và độ dài phần còn lành."""
    ra, i = [], 0
    while i + DAU.size <= len(du_lieu):
        crc, dk, dv = DAU.unpack_from(du_lieu, i)
        dau_v = i + DAU.size + dk
        cuoi = dau_v + (0 if dv == XOA else dv)
        if cuoi > len(du_lieu) or zlib.crc32(du_lieu[i + 4:cuoi]) != crc:
            break
        ra.append((du_lieu[i + DAU.size:dau_v], None if dv == XOA else du_lieu[dau_v:cuoi], dau_v))
        i = cuoi
    return ra, i
