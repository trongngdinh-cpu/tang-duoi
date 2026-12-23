import copy

import torch
from torch import nn


@torch.no_grad()
def do(model, nap):
    cu = model.training
    model.eval()  # tắt dropout, BatchNorm dùng số tích lũy
    tong, dung, n = 0.0, 0, 0
    for x, y in nap:
        z = model(x)
        tong += nn.functional.cross_entropy(z, y, reduction="sum").item()  # cộng theo mẫu, chia một lần ở cuối
        dung += (z.argmax(1) == y).sum().item()
        n += len(y)
    model.train(cu)
    return tong / n, dung / n


def train(model, nap_train, nap_val, toi_da=50, kien_nhan=5, lr=1e-2):
    opt = torch.optim.AdamW(model.parameters(), lr=lr)
    tot, ban_luu, cho, lich_su = float("inf"), copy.deepcopy(model.state_dict()), 0, []
    for _ in range(toi_da):
        model.train()
        for x, y in nap_train:
            opt.zero_grad()
            nn.functional.cross_entropy(model(x), y).backward()
            opt.step()
        v, _ = do(model, nap_val)
        lich_su.append(v)
        if v < tot:
            # state_dict() trả về chính các tensor đang được sửa. Không deepcopy thì "bản lưu" sẽ đổi theo
            tot, ban_luu, cho = v, copy.deepcopy(model.state_dict()), 0
        else:
            cho += 1
            if cho >= kien_nhan:
                break
    model.load_state_dict(ban_luu)
    return {"epoch": len(lich_su), "tot_nhat": tot, "lich_su": lich_su}
