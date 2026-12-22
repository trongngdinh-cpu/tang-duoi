# %% [markdown]
# # RNN và LSTM: máy đặt tên
# Đi cùng bài **RNN và LSTM**. Học từ một danh sách tên tiếng Việt không dấu ngắn, rồi tự nghĩ ra tên mới, từng chữ cái một.
# %%
import torch
import torch.nn as nn

torch.manual_seed(0)
ten = """an anh bao bich binh cam chau chi cuong dai dan dao dat diep dinh dong duc dung duong giang gia ha hai han hanh hao
hien hiep hieu hoa hoai hoang hong hung huong huy huyen khai khang khanh khoa khoi kien kieu kim lam lan linh loan loc long ly
mai manh minh my nam nga ngan nghia ngoc nguyen nhan nhat nhi nhung ninh oanh phat phong phu phuc phung phuong quan quang quoc
quyen quynh son tai tam tan thai thanh thao thi thien thinh thoa thu thuan thuy tien tin toan tra trang tri trinh trong truc
trung truong tu tuan tung tuyen tuyet uyen van viet vinh vu vuong vy xuan yen""".split()
chu = "." + "".join(sorted(set("".join(ten))))  # "." vừa là bắt đầu vừa là kết thúc
so = {c: i for i, c in enumerate(chu)}
print(len(ten), "tên,", len(chu), "ký tự")
# %%
dai = max(map(len, ten)) + 1
X = torch.zeros(len(ten), dai, dtype=torch.long); Y = torch.full((len(ten), dai), -100)  # -100: ô đệm, loss bỏ qua
for i, t in enumerate(ten):
    s = [so[c] for c in "." + t + "."]
    X[i, :len(s) - 1] = torch.tensor(s[:-1]); Y[i, :len(s) - 1] = torch.tensor(s[1:])
print("vào:", X[1].tolist(), "\nra: ", Y[1].tolist())
# %%
class May(nn.Module):
    def __init__(self, loai, an=32):
        super().__init__()
        self.nhung, self.rnn, self.dau = nn.Embedding(len(chu), 16), loai(16, an, batch_first=True), nn.Linear(an, len(chu))

    def forward(self, x, nho=None):
        h, nho = self.rnn(self.nhung(x), nho)
        return self.dau(h), nho


for loai in (nn.RNN, nn.LSTM):
    torch.manual_seed(0); m = May(loai); opt = torch.optim.AdamW(m.parameters(), lr=1e-2)
    for buoc in range(61):
        L = nn.functional.cross_entropy(m(X)[0].flatten(0, 1), Y.flatten())
        opt.zero_grad(); L.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step()
        if buoc % 20 == 0: print(f"{loai.__name__:5} bước {buoc:3} loss {L.item():.2f}")
# %% [markdown]
# Loss không thể về 0: sau chữ `t` có thể là `a`, `h`, `r`, `u`... Đoán đúng hoàn toàn là bất khả.
#
# ## Sinh tên mới
# Đưa từng chữ vào, lấy ra phân phối của chữ tiếp theo, rút ngẫu nhiên, rồi đưa chữ đó vào lại. LLM sinh văn bản y như vậy.
# %%
@torch.no_grad()
def dat_ten(nhiet=1.0):
    x, nho, ra = torch.zeros(1, 1, dtype=torch.long), None, ""
    while len(ra) < 10:
        s, nho = m(x, nho)
        x = torch.multinomial((s[:, -1] / nhiet).softmax(-1), 1)
        if x.item() == 0: break
        ra += chu[x.item()]
    return ra


moi = [dat_ten() for _ in range(40)]
print("chưa có trong danh sách:", sorted({t for t in moi if t not in ten}))
print(f"chép lại tên cũ: {sum(t in ten for t in moi)}/40")
# %% [markdown]
# ## Tự làm
# 1. Đổi `nhiet` thành 0.2 rồi 2.0. Tên thay đổi thế nào? Vì sao?
# 2. Train 600 bước. Tỉ lệ chép lại tên cũ tăng hay giảm? Đó là hiện tượng gì?
# 3. Thay danh sách bằng tên các quân cờ, món ăn, hay tên lớp của bạn.
