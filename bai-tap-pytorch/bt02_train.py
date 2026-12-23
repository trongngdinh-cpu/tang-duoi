"""Bài 2: vòng lặp train dùng được cho mọi model phân lớp."""
import torch
from torch import nn


@torch.no_grad()
def do(model: nn.Module, nap) -> tuple[float, float]:
    """Trả về (loss cross-entropy trung bình trên mỗi MẪU, độ chính xác) trên cả bộ `nap`.

    - `nap` cho ra các cặp (x, y). Batch cuối có thể nhỏ hơn, đừng lấy trung bình của trung bình.
    - Phải chuyển sang chế độ eval trong lúc đo, rồi trả model về đúng chế độ cũ.
    """
    raise NotImplementedError


def train(model: nn.Module, nap_train, nap_val, toi_da: int = 50, kien_nhan: int = 5, lr: float = 1e-2) -> dict:
    """Train bằng AdamW và cross-entropy, có early stopping theo loss val.

    - Loss val không thấp hơn mức tốt nhất trong `kien_nhan` epoch liên tiếp thì dừng.
    - Kết thúc thì model phải mang trọng số của epoch có loss val TỐT NHẤT, không phải của epoch cuối.
    - Trả về {"epoch": số epoch đã chạy, "tot_nhat": loss val tốt nhất, "lich_su": list loss val từng epoch}.
    """
    raise NotImplementedError
