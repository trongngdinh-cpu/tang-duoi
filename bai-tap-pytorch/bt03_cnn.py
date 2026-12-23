"""Bài 3: một CNN nhỏ cho ảnh xám 28 × 28."""
import torch
from torch import nn


class MangAnh(nn.Module):
    """(n, 1, 28, 28) → (n, so_lop) logits.

    Kiến trúc: hai khối, mỗi khối gồm Conv 3×3 giữ nguyên kích thước, BatchNorm, ReLU, MaxPool 2.
    Khối đầu ra 16 kênh, khối sau ra 32 kênh. Rồi lấy trung bình cả bản đồ (global average pooling)
    để còn (n, 32), cuối cùng là một lớp Linear.

    Trả về logits, không softmax. Vì lấy trung bình cả bản đồ nên ảnh to nhỏ khác nhau vẫn chạy.
    """

    def __init__(self, so_lop: int = 10):
        super().__init__()
        raise NotImplementedError

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        raise NotImplementedError


def dem_tham_so(model: nn.Module) -> int:
    """Số tham số sẽ được train (bỏ qua các tham số bị đóng băng)."""
    raise NotImplementedError
