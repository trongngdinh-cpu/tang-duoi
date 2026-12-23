import torch
from bt02_train import do, train
from torch import nn
from torch.utils.data import DataLoader, TensorDataset


def bo(n, hat, nhieu=0.0, batch=32):
    g = torch.Generator().manual_seed(hat)
    x = torch.randn(n, 2, generator=g)
    y = (x[:, 0] * x[:, 1] > 0).long()
    doi = torch.rand(n, generator=g) < nhieu
    return DataLoader(TensorDataset(x, torch.where(doi, 1 - y, y)), batch_size=batch)


def mang(p=0.0, rong=32):
    return nn.Sequential(nn.Linear(2, rong), nn.ReLU(), nn.Dropout(p), nn.Linear(rong, 2))


def test_do_tinh_theo_mau():
    m, nap = mang(), bo(70, 1, batch=64)  # batch cuối chỉ có 6 mẫu
    x, y = nap.dataset.tensors
    with torch.no_grad():
        z = m(x)
    loss, dung = do(m, nap)
    assert abs(loss - nn.functional.cross_entropy(z, y).item()) < 1e-5, "đang lấy trung bình của các trung bình batch"
    assert abs(dung - (z.argmax(1) == y).float().mean().item()) < 1e-6


def test_do_tat_dropout_va_tra_lai_che_do():
    m, nap = mang(0.5), bo(64, 2)
    m.train()
    assert do(m, nap) == do(m, nap), "hai lần đo ra hai số khác nhau: quên eval()"
    assert m.training, "đo xong phải trả model về chế độ train"
    m.eval()
    do(m, nap)
    assert not m.training, "model đang ở chế độ eval thì đo xong vẫn phải ở eval"


def test_do_khong_giu_do_thi():
    m = mang()
    do(m, bo(32, 3))
    assert all(p.grad is None for p in m.parameters())


def test_train_hoc_duoc_xor():
    m = mang()
    kq = train(m, bo(600, 4), bo(200, 5), toi_da=60)
    assert do(m, bo(300, 6))[1] > 0.93, f"độ chính xác {do(m, bo(300, 6))[1]:.0%}"
    assert kq["epoch"] == len(kq["lich_su"]) <= 60


def test_dung_som_va_lay_lai_ban_tot_nhat():
    m, val = mang(rong=256), bo(200, 8, nhieu=0.3)
    kq = train(m, bo(60, 7, nhieu=0.3), val, toi_da=200, kien_nhan=4)  # dữ liệu ít, nhiều nhãn sai: chắc chắn học vẹt
    ls = kq["lich_su"]
    assert kq["epoch"] < 200, "không dừng sớm"
    assert kq["tot_nhat"] == min(ls) and len(ls) - 1 - ls.index(min(ls)) == 4, "phải dừng đúng sau 4 epoch không khá hơn"
    assert abs(do(m, val)[0] - min(ls)) < 1e-6, "model đang mang trọng số của epoch cuối, không phải epoch tốt nhất"
