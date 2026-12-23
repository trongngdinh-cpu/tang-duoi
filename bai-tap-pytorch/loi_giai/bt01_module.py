import torch
from torch import nn


class TuyenTinh(nn.Module):
    def __init__(self, vao, ra):
        super().__init__()
        self.W = nn.Parameter(torch.randn(vao, ra) / vao**0.5)  # nn.Parameter tự đăng ký với module
        self.b = nn.Parameter(torch.zeros(ra))

    def forward(self, x):
        return x @ self.W + self.b


def mot_buoc(model, opt, x, y):
    opt.zero_grad()  # xóa gradient của bước trước, vì PyTorch cộng dồn
    loss = nn.functional.mse_loss(model(x), y)
    loss.backward()
    opt.step()
    return loss.item()  # .item() lấy số ra khỏi đồ thị. Giữ nguyên tensor thì giữ luôn cả đồ thị trong bộ nhớ
