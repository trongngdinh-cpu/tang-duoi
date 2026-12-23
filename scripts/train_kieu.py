"""Train mini GPT theo ký tự trên Truyện Kiều, rồi xuất trọng số 8 bit cho minh họa chạy trong trang.

    python scripts/train_kieu.py            # khoảng 15 phút trên CPU
Ra hai file: public/mo-hinh/kieu.json (trọng số int8, từ điển) và tests/unit/kieu-mau.json (logits mẫu để so với bản TypeScript).
"""
import base64
import json
import sys
import time
from pathlib import Path

import torch
import torch.nn as nn
import torch.nn.functional as F

GOC = Path(__file__).parent.parent
D, DAU, LOP, T = 96, 4, 3, 96


class Khoi(nn.Module):
    def __init__(self, p):
        super().__init__()
        self.n1, self.n2 = nn.LayerNorm(D), nn.LayerNorm(D)
        self.qkv, self.ra = nn.Linear(D, 3 * D, bias=False), nn.Linear(D, D, bias=False)
        self.len, self.xuong, self.p = nn.Linear(D, 4 * D), nn.Linear(4 * D, D), p

    def forward(self, x):
        B, t, _ = x.shape
        q, k, v = (a.view(B, t, DAU, D // DAU).transpose(1, 2) for a in self.qkv(self.n1(x)).split(D, 2))
        a = F.scaled_dot_product_attention(q, k, v, is_causal=True, dropout_p=self.p if self.training else 0)
        x = x + F.dropout(self.ra(a.transpose(1, 2).reshape(B, t, D)), self.p, self.training)
        return x + F.dropout(self.xuong(F.relu(self.len(self.n2(x)))), self.p, self.training)


class GPT(nn.Module):
    def __init__(self, V, p=0.2):
        super().__init__()
        self.tu, self.vt, self.p = nn.Embedding(V, D), nn.Embedding(T, D), p
        self.khoi, self.n = nn.ModuleList(Khoi(p) for _ in range(LOP)), nn.LayerNorm(D)
        for ten, w in self.named_parameters():
            if w.dim() == 2:
                nn.init.normal_(w, 0, 0.02 / (2 * LOP) ** 0.5 if ten.endswith(("ra.weight", "xuong.weight")) else 0.02)

    def forward(self, i):
        x = F.dropout(self.tu(i) + self.vt(torch.arange(i.shape[1])), self.p, self.training)
        for k in self.khoi:
            x = k(x)
        return self.n(x) @ self.tu.weight.T  # dùng chung bảng embedding với lớp cuối


def nen(w: torch.Tensor) -> dict:
    """Mỗi hàng một hệ số, mỗi số còn 8 bit. Đúng cách làm ở bài Lượng tử hóa."""
    w = w.detach().reshape(w.shape[0], -1) if w.dim() > 1 else w.detach().reshape(1, -1)
    s = w.abs().amax(1, keepdim=True).clamp(min=1e-8) / 127
    return {"co": list(w.shape), "s": [float(f"{x:.6g}") for x in s.ravel()], "b": base64.b64encode((w / s).round().to(torch.int8).numpy().tobytes()).decode()}


def main(buoc: int) -> None:
    torch.manual_seed(1)
    chu = (GOC / "notebooks/du-lieu/kieu.txt").read_text(encoding="utf8")
    bang = sorted(set(chu)); so = {c: i for i, c in enumerate(bang)}
    ids = torch.tensor([so[c] for c in chu]); n = int(len(ids) * 0.92); train, val = ids[:n], ids[n:]
    m = GPT(len(bang)); print(sum(p.numel() for p in m.parameters()), "tham số,", len(bang), "ký tự", flush=True)
    opt = torch.optim.AdamW(m.parameters(), lr=1e-3, weight_decay=0.1, betas=(0.9, 0.99))
    lich = torch.optim.lr_scheduler.OneCycleLR(opt, 2e-3, total_steps=buoc, pct_start=0.05)
    lo = lambda t, B: torch.stack([t[i:i + T + 1] for i in torch.randint(len(t) - T - 1, (B,))])
    ham = lambda b: F.cross_entropy(m(b[:, :-1]).flatten(0, 1), b[:, 1:].flatten())
    t0, tot = time.time(), (9e9, None)
    for s in range(buoc):
        m.train(); L = ham(lo(train, 48)); opt.zero_grad(); L.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step(); lich.step()
        if s % 250 == 249 or s == buoc - 1:
            m.eval()
            with torch.no_grad():
                g = torch.Generator().manual_seed(0)
                v = sum(ham(torch.stack([val[i:i + T + 1] for i in torch.randint(len(val) - T - 1, (48,), generator=g)])).item() for _ in range(6)) / 6
            print(f"bước {s + 1}: train {L.item():.3f}, val {v:.3f}, {time.time() - t0:.0f} giây", flush=True)
            if v < tot[0]:
                tot = (v, {k: w.clone() for k, w in m.state_dict().items()})
    m.load_state_dict(tot[1]); m.eval()
    w = {k: nen(v) for k, v in m.state_dict().items()}
    (GOC / "public/mo-hinh").mkdir(parents=True, exist_ok=True)
    (GOC / "public/mo-hinh/kieu.json").write_text(json.dumps({"bang": "".join(bang), "D": D, "dau": DAU, "lop": LOP, "T": T, "val": round(tot[0], 3), "w": w}, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    # nạp lại bản 8 bit để logits mẫu khớp đúng thứ mà trang web đọc được
    sd = m.state_dict()
    for k, x in w.items():
        b = torch.frombuffer(bytearray(base64.b64decode(x["b"])), dtype=torch.int8).float().view(x["co"]) * torch.tensor(x["s"]).view(-1, 1)
        sd[k].copy_(b.view(sd[k].shape))
    with torch.no_grad():
        v8 = sum(ham(torch.stack([val[i:i + T + 1] for i in torch.randint(len(val) - T - 1, (48,), generator=torch.Generator().manual_seed(j))])).item() for j in range(6)) / 6
        cau = "trăm năm trong cõi người ta,\nchữ "
        lg = m(torch.tensor([[so[c] for c in cau]]))[0, -1]
        (GOC / "tests/unit/kieu-mau.json").write_text(json.dumps({"cau": cau, "logits": [round(float(x), 4) for x in lg]}))
        print(f"val sau khi nén 8 bit: {v8:.3f}")
        torch.manual_seed(0); i = torch.tensor([[so["\n"]]])
        for _ in range(500):
            i = torch.cat([i, torch.multinomial((m(i[:, -T:])[:, -1] / 0.7).softmax(-1), 1)], 1)
        print("".join(bang[j] for j in i[0]))
    torch.save(m.state_dict(), "/tmp/kieu.pt")


main(int(sys.argv[1]) if len(sys.argv) > 1 else 4000)
