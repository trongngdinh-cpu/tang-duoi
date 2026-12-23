import torch
from torch.nn.utils.rnn import pad_sequence
from torch.utils.data import Dataset

DEM = 0


class DuLieuCau(Dataset):
    def __init__(self, cau, nhan, bang):
        self.ids = [torch.tensor([bang.get(t, 1) for t in c.lower().split()], dtype=torch.long) for c in cau]
        self.nhan = nhan

    def __len__(self):
        return len(self.ids)

    def __getitem__(self, i):
        return self.ids[i], self.nhan[i]


def gom(cac_mau):
    ids, nhan = zip(*cac_mau)
    dai = torch.tensor([len(x) for x in ids])
    bang = pad_sequence(ids, batch_first=True, padding_value=DEM)
    # Mặt nạ tính từ độ dài, không phải từ "khác 0", để không phụ thuộc số nào được chọn làm đệm
    mat_na = torch.arange(bang.shape[1])[None] < dai[:, None]
    return bang, mat_na, torch.tensor(nhan, dtype=torch.long)


def trung_binh_co_mat_na(vec, mat_na):
    m = mat_na[..., None].to(vec.dtype)
    return (vec * m).sum(1) / m.sum(1).clamp(min=1)  # clamp để câu rỗng không chia cho 0
