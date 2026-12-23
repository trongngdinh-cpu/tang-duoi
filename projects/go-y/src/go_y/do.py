"""python -m go_y.do: so trie với cách duyệt hết danh sách."""
import random
import time

from .cay import Cay
from .chu import khong_dau

TU = "học máy toán đại số python cơ bản nâng cao mạng nơ ron dữ liệu thuật giải tìm kiếm đồ thị cây nhị phân bài tập đề thi ôn cuối kỳ".split()


def main(n: int = 50_000) -> None:
    r = random.Random(0)
    ds = {" ".join(r.choices(TU, k=r.randint(2, 6))): r.randrange(10 ** 6) for _ in range(n)}
    cay = Cay()
    t = time.perf_counter()
    for c, d in ds.items():
        cay.them(c, d)
    print(f"{len(ds)} câu, dựng cây {time.perf_counter() - t:.1f} giây")
    tran = [(khong_dau(c), c, d) for c, d in ds.items()]
    for dau in ("h", "hoc may", "hoc may toan dai"):
        t = time.perf_counter(); a = cay.goi_y(dau); ta = time.perf_counter() - t
        t = time.perf_counter(); b = sorted((c for s, c, _ in tran if s.startswith(dau)), key=lambda c: (not c.startswith(dau), -ds[c], c))[:5]; tb = time.perf_counter() - t
        assert a == b
        print(f"{dau:18} trie {ta * 1e6:7.0f} micro giây, duyệt hết {tb * 1e6:9.0f}, nhanh gấp {tb / ta:.0f}")


if __name__ == "__main__":
    main()
