import numpy as np


def softmax(x):
    e = np.exp(x - x.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)


class GPT:
    def __init__(self, d: dict):
        self.w, self.D, self.dau, self.lop, self.T, self.bang = d["w"], d["D"], d["dau"], d["lop"], d["T"], d["bang"]
        self.so = {c: i for i, c in enumerate(self.bang)}

    def ma_hoa(self, chu: str) -> list[int]:
        la = {c for c in chu if c not in self.so}
        if la:
            raise ValueError(f"model chưa từng thấy ký tự {sorted(la)}")
        return [self.so[c] for c in chu]

    def giai_ma(self, ids) -> str:
        return "".join(self.bang[i] for i in ids)

    def _norm(self, x, ten):
        x = x - x.mean(-1, keepdims=True)
        return x / np.sqrt((x * x).mean(-1, keepdims=True) + 1e-5) * self.w[ten + ".weight"] + self.w[ten + ".bias"]

    def chay(self, ids, cache: list | None = None) -> np.ndarray:
        """Logits (số token mới, cỡ từ điển). Có cache thì ids chỉ gồm token mới, và cache được nối thêm tại chỗ."""
        w, n, h = self.w, len(ids), self.D // self.dau
        cu = cache[0][0].shape[1] if cache else 0
        if cu + n > self.T:
            raise ValueError(f"dài {cu + n}, model chỉ nhìn được {self.T}")
        x = w["tu.weight"][np.asarray(ids)] + w["vt.weight"][cu:cu + n]
        che = np.triu(np.full((n, cu + n), -np.inf, np.float32), cu + 1)
        for l in range(self.lop):
            k_ = f"khoi.{l}."
            q, k, v = (a.reshape(n, self.dau, h).transpose(1, 0, 2) for a in np.split(self._norm(x, k_ + "n1") @ w[k_ + "qkv.weight"].T, 3, -1))
            if cache is not None:
                if cu:
                    k, v = np.concatenate([cache[l][0], k], 1), np.concatenate([cache[l][1], v], 1)
                cache[l:l + 1] = [(k, v)]
            a = softmax(q @ k.transpose(0, 2, 1) / np.sqrt(h) + che) @ v
            x = x + a.transpose(1, 0, 2).reshape(n, self.D) @ w[k_ + "ra.weight"].T
            m = np.maximum(0, self._norm(x, k_ + "n2") @ w[k_ + "len.weight"].T + w[k_ + "len.bias"])
            x = x + m @ w[k_ + "xuong.weight"].T + w[k_ + "xuong.bias"]
        return self._norm(x, "n") @ w["tu.weight"].T
