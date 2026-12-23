"""Bài 5: một khối Transformer kiểu GPT, pre-norm, có mặt nạ nhân quả."""
import torch
from torch import nn


class Attention(nn.Module):
    """Multi-head self-attention nhân quả. d phải chia hết cho dau.

    - Một nn.Linear(d, 3 * d) làm ra Q, K, V cùng lúc, một nn.Linear(d, d) ở cuối.
    - Được dùng torch.nn.functional.scaled_dot_product_attention với is_causal=True.
    - d không chia hết cho dau thì ném ValueError ngay lúc tạo.
    """

    def __init__(self, d: int, dau: int):
        super().__init__()
        raise NotImplementedError

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        raise NotImplementedError


class Khoi(nn.Module):
    """x = x + attention(norm(x)), rồi x = x + mlp(norm(x)). MLP: d → 4d → GELU → d."""

    def __init__(self, d: int, dau: int):
        super().__init__()
        raise NotImplementedError

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        raise NotImplementedError
