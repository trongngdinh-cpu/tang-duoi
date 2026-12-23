"""Bài 6: LoRA bọc quanh nn.Linear có sẵn."""
import torch
from torch import nn


class LoRA(nn.Module):
    """y = goc(x) + (alpha / r) * x A^T B^T

    - `goc` là một nn.Linear đã train. Đóng băng nó, chỉ A và B được học.
    - A: (r, vào), khởi tạo ngẫu nhiên. B: (ra, r), khởi tạo bằng 0 để lúc đầu model y như cũ.
    """

    def __init__(self, goc: nn.Linear, r: int = 8, alpha: float = 16.0):
        super().__init__()
        raise NotImplementedError

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        raise NotImplementedError

    def gop(self) -> nn.Linear:
        """Trả về một nn.Linear MỚI đã cộng phần LoRA vào trọng số, để lúc chạy thật không tốn thêm phép nhân."""
        raise NotImplementedError


def gan(model: nn.Module, ten: tuple[str, ...], r: int = 8, alpha: float = 16.0) -> int:
    """Đóng băng cả model, rồi thay mọi nn.Linear có tên thuộc `ten` (tên ở cấp cuối, ví dụ "qkv") bằng LoRA.

    Trả về số lớp đã thay. Gợi ý: nn.Module.named_modules, get_submodule, setattr.
    """
    raise NotImplementedError
