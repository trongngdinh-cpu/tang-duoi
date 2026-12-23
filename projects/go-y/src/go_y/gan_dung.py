"""Gõ sai vẫn ra: đi trên trie, mang theo một hàng của bảng edit distance, nhánh nào không cứu được thì cắt."""
from .cay import Cay
from .chu import khong_dau


def tim(cay: Cay, dau: str, toi_da: int = 1, k: int = 5) -> list[tuple[int, str]]:
    q = khong_dau(dau)
    tot: dict[str, int] = {}

    def di(n, hang):
        if hang[-1] <= toi_da:
            for c in n.dau:
                tot[c] = min(tot.get(c, 99), hang[-1])
        for ch, con in n.con.items():
            moi = [hang[0] + 1]
            for j, x in enumerate(q, 1):
                moi.append(min(moi[-1] + 1, hang[j] + 1, hang[j - 1] + (x != ch)))
            if min(moi) <= toi_da:
                di(con, moi)

    di(cay.goc, list(range(len(q) + 1)))
    return sorted(((d, c) for c, d in tot.items()), key=lambda t: (t[0], -cay.diem[t[1]], t[1]))[:k]
