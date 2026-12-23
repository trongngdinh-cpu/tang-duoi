from torch import nn


def khoi(vao, ra):
    # bias=False vì BatchNorm đứng ngay sau đã có độ lệch riêng
    return nn.Sequential(nn.Conv2d(vao, ra, 3, padding=1, bias=False), nn.BatchNorm2d(ra), nn.ReLU(), nn.MaxPool2d(2))


class MangAnh(nn.Module):
    def __init__(self, so_lop=10):
        super().__init__()
        self.than = nn.Sequential(khoi(1, 16), khoi(16, 32))
        self.dau = nn.Linear(32, so_lop)

    def forward(self, x):
        return self.dau(self.than(x).mean(dim=(2, 3)))  # trung bình theo cao và rộng, còn (n, 32)


def dem_tham_so(model):
    return sum(p.numel() for p in model.parameters() if p.requires_grad)
