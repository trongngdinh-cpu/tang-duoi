"""Bài 4: đưa các câu dài ngắn khác nhau vào cùng một batch."""
import torch
from torch.utils.data import Dataset

DEM = 0  # số hiệu dành riêng cho chỗ đệm


class DuLieuCau(Dataset):
    """Mỗi phần tử là (tensor số hiệu token kiểu long, nhãn).

    - `cau` là list chuỗi, `nhan` là list số nguyên, `bang` là dict từ → số hiệu (bắt đầu từ 2).
    - Tách từ bằng .lower().split(). Từ không có trong bảng thì dùng số hiệu 1. Số 0 dành cho đệm.
    """

    def __init__(self, cau, nhan, bang):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def __getitem__(self, i):
        raise NotImplementedError


def gom(cac_mau):
    """collate_fn cho DataLoader. Trả về (ids, mat_na, nhan).

    - ids: (batch, dài nhất), đệm số 0 ở bên phải.
    - mat_na: cùng shape, kiểu bool, True ở token thật.
    - nhan: tensor long.
    """
    raise NotImplementedError


def trung_binh_co_mat_na(vec: torch.Tensor, mat_na: torch.Tensor) -> torch.Tensor:
    """vec (batch, dài, d) → (batch, d): trung bình chỉ trên token thật. Câu rỗng thì ra vector 0, không ra nan."""
    raise NotImplementedError
