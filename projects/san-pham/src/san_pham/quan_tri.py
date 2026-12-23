"""docker compose exec web python -m san_pham.quan_tri them ten [giới hạn mỗi phút]: in ra khóa, chỉ hiện một lần này."""
import secrets
import sys

import psycopg

from .cau_hinh import DB
from .chung import bam_khoa


def main(viec: str, ten: str, gioi_han: str = "20") -> None:
    with psycopg.connect(DB) as c:
        if viec == "them":
            khoa = "td_" + secrets.token_urlsafe(32)
            c.execute("INSERT INTO nguoi(ten, khoa_bam, gioi_han) VALUES (%s, %s, %s)", (ten, bam_khoa(khoa), int(gioi_han)))
            print(khoa)
        elif viec == "xoa":
            c.execute("DELETE FROM nguoi WHERE ten = %s", (ten,))
        else:
            sys.exit(__doc__)


if __name__ == "__main__":
    main(*sys.argv[1:])
