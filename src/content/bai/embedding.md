---
title: Embedding, bảng tra biến tên thành vector
phase: 6
order: 9
summary: Biến từ, sản phẩm, người dùng thành vector học được. Bên trong chỉ là một bảng và phép lấy hàng.
pattern: tra bảng, rồi chỉnh đúng những hàng đã tra
needs: [dropout, giam-chieu]
mainTask: embedding
lab:
  id: embedding
  title: Tra bảng và chỉnh bảng
  text: Token nào xuất hiện thì hàng đó được học, xuất hiện hai lần thì học hai lần.
videos:
  - "TCH_1BHY58I | Building makemore Part 2 - MLP | Andrej Karpathy | Từ đầu tới hết phần nhúng ký tự | Tự tay dựng bảng embedding cho 27 ký tự rồi vẽ nó ra. | Vì sao các nguyên âm tự đứng gần nhau?"
sources:
  - "PyTorch, nn.Embedding | https://docs.pytorch.org/docs/stable/generated/torch.nn.Embedding.html | Lớp Embedding chính thức"
  - "Matrix Factorization Techniques for Recommender Systems | https://datajobs.com/data-science-repo/Recommender-Systems-[Netflix].pdf | Gợi ý phim bằng vector ẩn"
---

# 1. Số hiệu không nói lên điều gì
> Mèo là số 17, chó là số 18, ô tô là số 19.

:::hoi doan-1 tay
Đưa thẳng số hiệu 17, 18, 19 vào mạng neural thì mạng hiểu gì?
- [ ] Ba thứ khác nhau, không liên quan :: Với mạng, 18 nằm giữa 17 và 19.
- [x] Chó là trung bình cộng của mèo và ô tô :: Con số mang thứ tự và khoảng cách, mà số hiệu thì không có ý nghĩa đó. Phải đổi sang thứ khác.
- [ ] Mèo và chó đều là động vật :: Nó không có cách nào biết từ con số.
:::

:::hoi nhac-1 tay
Nhắc bài Giảm chiều. Vector 300 số vẽ được lên màn hình bằng cách nào?
- [x] PCA hoặc t-SNE đưa về 2 hay 3 chiều :: Đó cũng là cách người ta nhìn vào không gian embedding.
- [ ] Lấy hai số đầu tiên làm tọa độ ngang và dọc :: Hai số đầu không có gì đặc biệt.
- [ ] Không thể :: Vẽ được, chỉ mất bớt thông tin.
:::

# 2. Hồ sơ của từng người
> Lớp trưởng không nhớ bạn bằng mã sinh viên. Bạn ấy nhớ: cao, thích bóng đá, hay ngủ gật.

Embedding là một tủ hồ sơ. Mỗi token có một tờ gồm vài trăm con số. Lúc đầu các con số là ngẫu nhiên. Sau khi train, những token được dùng giống nhau có tờ hồ sơ giống nhau.

Không ai đặt tên cho từng con số. Bạn không tìm được ô "là động vật". Ý nghĩa nằm ở **vị trí tương đối** giữa các vector.

# 3. Tra bảng là phép nhân ma trận trá hình
> Hiểu câu này thì embedding hết bí ẩn.

## Tính tay một lần

Từ điển có 4 token: 0 là "mèo", 1 là "chó", 2 là "ăn", 3 là "ngủ". Bảng $E$ có 4 hàng, mỗi hàng 2 số:

| Token | Vector |
|---|---|
| 0 mèo | (0,9; 0,1) |
| 1 chó | (0,8; 0,2) |
| 2 ăn | (0,1; 0,9) |
| 3 ngủ | (0,2; 0,7) |

Câu "mèo ngủ" thành số hiệu [0, 3], tra bảng ra hai hàng: (0,9; 0,1) và (0,2; 0,7). Hết. Đó là toàn bộ lượt xuôi.

So độ giống bằng dot product: mèo và chó là $0{,}72 + 0{,}02 = 0{,}74$. Mèo và ăn là $0{,}09 + 0{,}09 = 0{,}18$. Hai con vật gần nhau hơn, dù số hiệu 0 và 1 chỉ là số thứ tự, không mang nghĩa gì.

**Vì sao không dùng thẳng số hiệu?** Vì model sẽ tưởng token 3 "lớn gấp ba" token 1, và trung bình của "mèo" với "ăn" là "chó". Số hiệu chỉ là cái tên, phải đổi thành vector thì mới tính toán được.


Bảng $E$ có $V$ hàng (số token), $d$ cột. Token số $i$ viết thành vector one-hot $o_i$ (toàn 0, một số 1 ở vị trí $i$):

$$
o_i \, E = E_i
$$

Nhân one-hot với ma trận chính là lấy ra một hàng. Vậy embedding là một lớp `Linear` không độ lệch, nhưng bỏ qua phép nhân vì biết trước kết quả. Với $V = 50\,000$ thì nhanh hơn 50 000 lần.

**Lượt ngược**: chỉ những hàng đã tra mới nhận gradient. Token xuất hiện nhiều lần trong batch thì gradient **cộng dồn**. Token hiếm thì hồ sơ hầu như không được sửa, nên embedding của từ hiếm thường kém.

**Cỡ bảng**: GPT-2 có 50 257 token × 768 số = 38,6 triệu tham số, gần một phần ba cả mô hình bản nhỏ. Nên nhiều mô hình dùng chung bảng này cho cả đầu vào lẫn lớp cuối (*weight tying*).

:::hoi vi-sao tay
Vì sao embedding không chỉ dùng cho từ?
- [ ] Vì từ có quá nhiều :: Số lượng không phải lý do.
- [x] Mọi thứ có số hiệu mà không có thứ tự đều cần: người dùng, sản phẩm, bài hát, mã bưu chính :: YouTube nhúng cả video lẫn người xem vào một không gian, rồi gợi ý video ở gần bạn.
- [ ] Vì ảnh, âm thanh và mọi loại dữ liệu khác đều được đổi thành chữ trước khi đưa vào mạng neural :: Ảnh đã là các con số có ý nghĩa sẵn.
:::

# 4. Xuôi là lấy hàng, ngược là sửa hàng
> Câu gồm các số hiệu token. Bảng có 5 token, mỗi token 3 số.

:::thuat khoa=embedding
## Embedding
goi: hoc(cau, lr)
nhap: cau = [2, 0, 2] :: Các token trong câu (0 tới 4)
nhap: lr = 0.5 :: Learning rate
mau: Mọi token khác nhau | cau=[4, 1, 3]
mau: Một token lặp nhiều lần | cau=[1, 1, 1, 1]
kiem: 1 <= len(cau) <= 5 and all(t in range(5) for t in cau) and 0 < lr <= 2 :: 1 tới 5 token, mỗi token từ 0 tới 4.
ve: hang cau | ten=Câu đầu vào
ve: bang [[f"{v:g}" for v in h] for h in E] | hang=[f"token {k}" for k in range(5)] | tu=[(t, c) for c in range(3)] if t is not None else [] | ten=Bảng E, sáng là hàng đang dùng
ve: bang [[f"{v:g}" for v in h] for h in gE] | hang=[f"token {k}" for k in range(5)] | o=(t, 0) if t is not None and nguoc else None | ten=Gradient của bảng, đa số là 0
bien: k, t
---
#%%
E = [[0.2, -0.5, 1], [1, 0.4, 0], [-0.3, 0.8, 0.5], [0.6, 0, -1], [0, 1, 0.3]]
def hoc(cau, lr):
    gE, t, k, nguoc, ra = [[0, 0, 0] for _ in range(5)], None, None, False, []
    for k, t in enumerate(cau):  #= Xuôi: với mỗi token trong câu
        ra.append(list(E[t]))  #= Lấy ra hàng của nó  #: Vị trí {k} là token {t}, lấy hàng {t}: {E[t]}. Không có phép nhân nào.
    nguoc = True
    G = [[0.2 * (j + 1), -0.4, 0.2] for j in range(len(cau))]
    for k, t in enumerate(cau):  #= Ngược: với mỗi vị trí, có một gradient gửi về
        gE[t] = [round(a + b, 2) for a, b in zip(gE[t], G[k])]  #= CỘNG vào hàng của token đó  #: Vị trí {k} gửi về {[round(v, 2) for v in G[k]]}, cộng vào hàng {t}, thành {gE[t]}.
    t = None
    for h in range(5):
        E[h] = [round(a - lr * b, 2) for a, b in zip(E[h], gE[h])]
    so = len(set(cau))
    return ra  #= Chỉnh bảng  #: Chỉ {so} trên 5 hàng thay đổi. Các token không có mặt thì không học được gì.
:::

# 5. Tự code: lớp Embedding
> Cẩn thận với token lặp lại, `E[ids] -= g` làm sai.

:::code embedding
:::

# 6. Trong AI: gợi ý phim
> Mỗi người một vector, mỗi phim một vector. Điểm là dot product.

:::chay goi_y_phim.py
import numpy as np
r = np.random.default_rng(0)
phim = ["Mắt Biếc", "Hai Phượng", "Bố Già", "Lật Mặt", "Em Và Trịnh", "Đất Rừng"]
tinh_cam = np.array([1, 0, 0.6, 0.1, 1, 0.3])  #: Bản chất thật của từng phim. Máy **không được** xem hai dòng này.
hanh_dong = np.array([0, 1, 0.1, 0.9, 0, 0.5])
gu = r.random((60, 2)) * 5  #: 60 người, mỗi người thích tình cảm và hành động tới mức nào.
that = np.clip(gu[:, :1] * tinh_cam + gu[:, 1:] * hanh_dong, 1, 5)  #: Số sao mà mỗi người **sẽ** chấm.
u, p = np.nonzero(r.random((60, 6)) < 0.6)  #: Chỉ thấy khoảng 60% số ô. `u` là người, `p` là phim, của từng lượt chấm.
U = r.normal(0, 0.3, (60, 3))  #: Embedding của người: 60 hàng, 3 số.
P = r.normal(0, 0.3, (6, 3))  #: Embedding của phim.
tb = that[u, p].mean()
for _ in range(1500):
    e = tb + (U[u] * P[p]).sum(1) - that[u, p]  #: Đoán là trung bình cộng dot product của người với phim. `e` là sai số.
    gU, gP = np.zeros_like(U), np.zeros_like(P)
    np.add.at(gU, u, e[:, None] * P[p])  #: Cộng dồn gradient vào đúng hàng. Một người chấm 4 phim thì hàng của họ được cộng 4 lần.
    np.add.at(gP, p, e[:, None] * U[u])  #: Viết `gP[p] += ...` là **sai**: hàng trùng nhau chỉ được cộng một lần.
    U -= 0.02 * (gU + 0.5 * U)  #: Phần `0.5 * U` là weight decay, vì mỗi người có rất ít dữ liệu.
    P -= 0.005 * (gP + 0.5 * P)
an = np.ones((60, 6), bool)
an[u, p] = False  #: Những ô chưa từng thấy, dùng để chấm.
du_doan = tb + U @ P.T
print(f"sai số trên phim CHƯA chấm: {np.abs(du_doan - that)[an].mean():.2f} sao, đoán bừa trung bình: {np.abs(tb - that)[an].mean():.2f}")
N = P / np.linalg.norm(P, axis=1, keepdims=True)
S = N @ N.T  #: Độ giống cosine giữa mọi cặp phim.
for i in (0, 1):
    j = np.argsort(-S[i])[1]  #: Vị trí 0 là chính nó, nên lấy vị trí 1.
    print(f"giống {phim[i]} nhất: {phim[j]} ({S[i, j]:.2f})")
:::

Máy chưa từng được nghe chữ "tình cảm" hay "hành động". Nó tự suy ra từ việc ai chấm phim nào mấy sao.

# 7. Lỗi hay gặp
> Lỗi đầu tiên là lỗi NumPy rất khó thấy.

:::hoi loi-1
Token 1 xuất hiện hai lần. In ra gì?
```
import numpy as np
E = np.zeros(3)
E[[1, 1, 2]] += 1
print(E.tolist())
```
- [ ] [0.0, 2.0, 1.0] :: Đó là điều bạn muốn, nhưng NumPy không làm vậy.
- [x] [0.0, 1.0, 1.0] :: `E[ids] += g` đọc một lần, cộng, ghi một lần. Lần sau đè lần trước. Phải dùng `np.add.at(E, ids, g)`.
- [ ] Báo lỗi :: Chạy im lặng, đó mới là vấn đề.
:::

:::hoi loi-2 tay
`IndexError: index out of range in self` khi chạy `nn.Embedding(50257, 768)`. Vì sao?
- [ ] Hết bộ nhớ nên bảng chỉ được tạo một phần :: Lỗi hết bộ nhớ có thông báo khác.
- [x] Có số hiệu token từ 50 257 trở lên :: Thường do tokenizer và model không cùng một cặp, hoặc vừa thêm token đặc biệt mà quên nới bảng. Trên GPU lỗi này hiện ra rất khó hiểu, hãy chạy thử trên CPU.
- [ ] Vector quá dài :: 768 là số cột, không liên quan.
:::

# 8. Bài tập
> Bài cuối là một hệ gợi ý thật.

:::baitap mot-hot-la-tra-bang goi-y-gan-nhat phan-ra-ma-tran
:::

## Làm thêm trên máy: PyTorch thật

Trình duyệt không chạy được PyTorch, nên bài này làm trên máy bạn hoặc trên Colab, không cần GPU. Bạn viết `Dataset`, hàm gom batch có đệm, và lấy trung bình embedding mà không tính chỗ đệm.

1. Tải repo về: `git clone https://github.com/trongngdinh-cpu/tang-duoi`, rồi vào thư mục `bai-tap-pytorch`.
2. Cài: `pip install torch pytest numpy`.
3. Mở [bt04_du_lieu.py](https://github.com/trongngdinh-cpu/tang-duoi/blob/main/bai-tap-pytorch/bt04_du_lieu.py), thay từng chỗ `raise NotImplementedError`.
4. Chấm: `pytest tests/test_bt04.py -q`. Test đỏ sẽ nói sai ở đâu bằng tiếng Việt.

Lời giải nằm ở thư mục `loi_giai`. Thử thật ít nhất hai lần rồi hãy mở.

# 9. Kiểm tra
> Nhớ tủ hồ sơ.

:::giaithich giai-thich
Lớp Embedding làm gì? Vì sao nói nó tương đương với nhân one-hot với ma trận?
- Nó là một bảng, mỗi token một hàng gồm d con số học được.
- Đi xuôi là lấy ra các hàng ứng với số hiệu token.
- Nhân vector one-hot với ma trận cũng cho ra đúng hàng đó, nhưng tốn hàng nghìn phép nhân với 0.
- Khi train, chỉ các hàng được tra mới nhận gradient, lặp lại thì cộng dồn.
:::

:::hoi kt-1 tay
Bảng cho 30 000 token, vector 256 số. Bao nhiêu tham số?
- [x] 7,68 triệu :: 30 000 × 256. Không có độ lệch.
- [ ] 30 256 :: Phải nhân, không phải cộng.
- [ ] 256 :: Đó là một token.
:::
