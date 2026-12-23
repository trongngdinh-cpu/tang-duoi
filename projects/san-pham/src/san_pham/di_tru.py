"""Đổi bảng có thứ tự. Mỗi bước chạy đúng một lần, trong một giao dịch. Đã chạy rồi thì không sửa, chỉ thêm bước mới."""
import psycopg

from .cau_hinh import CHIEU, DB
from .chung import ghi_log

BUOC = [
    ("bảng gốc", f"""
        CREATE EXTENSION IF NOT EXISTS vector;
        CREATE TABLE nguoi(id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, ten TEXT NOT NULL UNIQUE, khoa_bam TEXT NOT NULL UNIQUE, gioi_han INT NOT NULL DEFAULT 20);
        CREATE TABLE tai_lieu(id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, nguoi_id BIGINT NOT NULL REFERENCES nguoi(id) ON DELETE CASCADE,
            ten TEXT NOT NULL, chu TEXT NOT NULL, tt TEXT NOT NULL DEFAULT 'cho', khoa_chong_trung TEXT, UNIQUE(nguoi_id, khoa_chong_trung));
        CREATE TABLE doan(tai_lieu_id BIGINT NOT NULL REFERENCES tai_lieu(id) ON DELETE CASCADE, so INT NOT NULL, nguoi_id BIGINT NOT NULL,
            chu TEXT NOT NULL, v vector({CHIEU}) NOT NULL, tim tsvector GENERATED ALWAYS AS (to_tsvector('simple', chu)) STORED, PRIMARY KEY(tai_lieu_id, so));
        CREATE INDEX doan_tim ON doan USING gin(tim);
        CREATE INDEX doan_nguoi ON doan(nguoi_id);"""),
    ("hàng đợi", """
        CREATE TABLE viec(id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY, tai_lieu_id BIGINT NOT NULL REFERENCES tai_lieu(id) ON DELETE CASCADE,
            han TIMESTAMPTZ NOT NULL DEFAULT now(), lan INT NOT NULL DEFAULT 0, tt TEXT NOT NULL DEFAULT 'cho', loi TEXT);
        CREATE INDEX viec_cho ON viec(han) WHERE tt = 'cho';"""),
    ("chỉ mục vector", "CREATE INDEX doan_v ON doan USING hnsw (v vector_cosine_ops);"),
]


def main() -> None:
    with psycopg.connect(DB, autocommit=True) as c:
        c.execute("SELECT pg_advisory_lock(7391)")  # hai máy cùng khởi động thì chỉ một máy được đổi bảng
        c.execute("CREATE TABLE IF NOT EXISTS _ban(so INT PRIMARY KEY, ten TEXT NOT NULL)")
        co = {s for s, in c.execute("SELECT so FROM _ban")}
        for so, (ten, sql) in enumerate(BUOC, 1):
            if so not in co:
                with c.transaction():
                    c.execute(sql)
                    c.execute("INSERT INTO _ban VALUES (%s, %s)", (so, ten))
                ghi_log("di_tru", so=so, ten=ten)


if __name__ == "__main__":
    main()
