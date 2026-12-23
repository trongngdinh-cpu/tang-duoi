"""Bài 1: lớp tuyến tính của riêng bạn, và một bước train.

Không dùng nn.Linear trong bài này. Được dùng nn.Module, nn.Parameter và phép nhân ma trận.
"""
import torch
from torch import nn


class TuyenTinh(nn.Module):
    """y = x W + b. W có shape (vao, ra), b có shape (ra,).

    - W khởi tạo ngẫu nhiên với độ lệch chuẩn 1 / căn(vao), b bằng 0.
    - Cả hai phải là nn.Parameter, nếu không optimizer sẽ không nhìn thấy.
    """

    def __init__(self, vao: int, ra: int):
        super().__init__()
        raise NotImplementedError

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        raise NotImplementedError


def mot_buoc(model: nn.Module, opt: torch.optim.Optimizer, x: torch.Tensor, y: torch.Tensor) -> float:
    """Một bước train với loss MSE. Trả về loss TRƯỚC khi cập nhật, là một số Python thường."""
    raise NotImplementedError
