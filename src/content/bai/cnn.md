---
title: CNN, nhìn ảnh bằng ô cửa trượt
phase: 6
order: 10
summary: Một bộ lọc nhỏ trượt khắp ảnh. Ít tham số hơn hàng trăm lần mà nhìn ảnh giỏi hơn MLP.
pattern: cùng một bộ trọng số, dùng lại ở mọi vị trí
needs: [embedding, ma-tran]
mainTask: conv2d
lab:
  id: cnn
  title: Bộ lọc trượt trên ảnh
  text: Vẽ một chữ nhỏ, đổi bộ lọc, xem nó sáng lên ở đâu.
videos:
  - "KuXjwB4LzSA | But what is a convolution? | 3Blue1Brown | Cả video, phần ảnh từ phút thứ 8 | Hình ảnh rõ nhất về phép trượt rồi nhân cộng. | Bộ lọc làm mờ ảnh có các con số thế nào?"
sources:
  - "Gradient-Based Learning Applied to Document Recognition | https://ieeexplore.ieee.org/document/726791 | LeNet, CNN đọc chữ số trên séc"
  - "CS231n, Convolutional Networks | https://cs231n.github.io/convolutional-networks/ | Kích thước, padding, stride, số tham số"
---

# 1. Tìm Wally
> Wally ở góc trái hay góc phải thì vẫn là Wally.

:::hoi doan-1 tay
MLP đã học nhận ra mèo ở góc trái ảnh. Mèo chạy sang góc phải thì sao?
- [ ] Vẫn nhận ra ngay :: Góc phải dùng những trọng số hoàn toàn khác.
- [x] Nó phải học lại từ đầu cho góc phải :: Với MLP, điểm ảnh số 5 và số 500 không liên quan gì nhau. CNN sửa đúng chỗ này: dùng **cùng một bộ lọc** ở mọi nơi.
- [ ] Nhận ra nhưng kém tự tin hơn một chút :: Thường là đoán sai hẳn.
:::

:::hoi nhac-1 tay
Nhắc bài Mạng nhiều lớp. Ảnh 224 × 224 màu, nối đầy đủ vào 1 000 neuron. Bao nhiêu trọng số?
- [ ] 224 nghìn :: Còn chiều cao, ba màu, và 1 000 neuron.
- [x] Khoảng 150 triệu :: 224·224·3·1 000. Chỉ riêng lớp đầu. Lớp tích chập 3 × 3 với 64 bộ lọc: 1 792.
- [ ] 1 triệu :: Tính lại: riêng ảnh đã có 150 nghìn số.
:::

# 2. Chiếc kính lúp có mẫu in sẵn
> Đưa kính lúp khắp ảnh. Chỗ nào giống mẫu thì đèn sáng.

Kính có mẫu "nét dọc". Rê từ trái sang phải, từ trên xuống dưới. Mỗi chỗ dừng, so khớp 9 điểm ảnh với mẫu, ghi lại độ sáng. Xong thì có một **bản đồ nét dọc** của cả ảnh.

Có 64 chiếc kính thì được 64 bản đồ. Lớp sau lại rê kính trên các bản đồ đó: "nét dọc cạnh nét ngang" là góc vuông. Lên nữa: mắt, tai, rồi mặt mèo.

Theo dõi shape của ảnh khi đi qua các lớp:

:::khung TensorCNN
:::

# 3. Phép tính
> So khớp là dot product. Bạn đã biết từ Phase 4.

## Vì sao không dùng MLP cho ảnh

Ảnh 224 × 224 màu có 150 528 con số. Lớp đầu của MLP với 1000 neuron cần **150 triệu** trọng số. Tệ hơn: mỗi neuron gắn với một vị trí cố định, nên con mèo ở góc trái và con mèo ở góc phải là hai bài học khác nhau.

CNN dùng hai ý:
1. **Nhìn cục bộ**: mỗi neuron chỉ nhìn một ô nhỏ, vì nét cạnh nằm trong một vùng nhỏ.
2. **Dùng chung trọng số**: cùng một bộ lọc rê khắp ảnh. Học được nét dọc ở một chỗ là biết nét dọc ở mọi chỗ.

**Bộ lọc** (*kernel, filter*) là bảng số nhỏ, thường 3 × 3. **Bản đồ đặc trưng** (*feature map*) là kết quả sau khi rê nó khắp ảnh.

:::chay loc_net_doc.py
import numpy as np
anh = np.zeros((5, 5))
anh[:, 2] = 1  #: Ảnh 5 × 5 có đúng một nét dọc ở giữa.
doc = np.array([[-1, 2, -1]] * 3)  #: Bộ lọc nét dọc: thích sáng ở giữa, ghét sáng ở hai bên.
ngang = doc.T  #: Xoay lại thành bộ lọc nét ngang.
def ap(anh, K, i, j):  #: Đặt bộ lọc vào một chỗ: nhân từng ô rồi cộng.
    return float((anh[i:i + 3, j:j + 3] * K).sum())
print("nét dọc, đúng chỗ:", ap(anh, doc, 1, 1))  #: 3 ô sáng × 2 = 6. Đèn sáng mạnh.
print("nét dọc, lệch một ô:", ap(anh, doc, 1, 0))  #: Nét rơi vào cột bị trừ.
print("tìm nét ngang:", ap(anh, ngang, 1, 1))  #: −1 + 2 − 1 = 0. Không thấy gì.
:::

Trong mạng thật không ai viết tay các con số −1, 2, −1. Chúng là trọng số, và gradient descent tự tìm ra. Người ta mở các mạng đã train ra xem thì thấy lớp đầu đúng là các bộ lọc nét và màu.


$$
\text{ra}[i, j] = \sum_{a} \sum_{b} \text{ảnh}[i + a,\; j + b] \cdot K[a, b]
$$

$K$ là bộ lọc, $a$ và $b$ chạy qua từng ô của bộ lọc. Đọc bằng lời: đặt bộ lọc lên góc $(i, j)$ của ảnh, nhân từng ô chồng nhau, cộng hết lại.

Kích thước đầu ra với ảnh $n$, bộ lọc $k$, viền $p$, bước $s$:

$$
\left\lfloor \frac{n + 2p - k}{s} \right\rfloor + 1
$$

Dấu $\lfloor \, \rfloor$ là làm tròn xuống. Ảnh 28, bộ lọc 3, không viền, bước 1 thì ra $28 - 3 + 1 = 26$.

- **Padding**: thêm viền 0 để giữ kích thước. $k = 3$ thì $p = 1$.
- **Stride**: nhảy 2 ô một lần, ảnh nhỏ đi một nửa.
- **Pooling**: mỗi ô 2 × 2 giữ số lớn nhất. Nét bị lệch một điểm thì kết quả vẫn vậy.
- **Kênh**: ảnh màu có 3 kênh, bộ lọc cũng dày 3 lớp, cộng tất cả lại thành một số.

Số tham số: $k^2 \cdot C_{vào} \cdot C_{ra} + C_{ra}$, **không** phụ thuộc cỡ ảnh.

**Vùng nhìn** (receptive field): hai lớp 3 × 3 chồng nhau thì mỗi ô nhìn thấy vùng 5 × 5 của ảnh gốc. Ba lớp là 7 × 7, ít tham số hơn một lớp 7 × 7.

:::hoi vi-sao tay
CNN là MLP bị trói tay: ô xa không được nối, trọng số phải dùng chung. Vì sao bị trói mà lại giỏi hơn?
- [ ] Vì ít phép tính hơn nên trong cùng một khoảng thời gian nó train được nhiều epoch hơn hẳn MLP :: Nhanh là lợi thế thêm.
- [x] Hai sợi dây trói đúng với bản chất của ảnh, nên nó cần ít dữ liệu hơn để học :: Điểm ảnh gần nhau thì liên quan, vật thể ở đâu cũng là nó. Giả định đúng gọi là *inductive bias*. Với dữ liệu khổng lồ thì Vision Transformer ít giả định hơn lại đuổi kịp.
- [ ] Vì nó sâu hơn :: Sâu bằng nhau thì CNN vẫn thắng trên ảnh.
:::

# 4. Trượt từng ô
> Số 1 là nét mực. Bộ lọc mặc định tìm cạnh dọc.

:::thuat khoa=conv2d
## Tích chập
goi: conv(anh, K, buoc)
nhap: anh = [[0, 0, 1, 0, 0], [0, 0, 1, 0, 0], [0, 0, 1, 0, 0], [0, 0, 1, 0, 0], [0, 0, 1, 0, 0]] :: Ảnh
nhap: K = [[-1, 2, -1], [-1, 2, -1], [-1, 2, -1]] :: Bộ lọc
nhap: buoc = 1 :: Bước trượt
mau: Cùng bộ lọc, nét ngang | anh=[[0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [1, 1, 1, 1, 1], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]]
mau: Bộ lọc làm mờ | K=[[1, 1, 1], [1, 1, 1], [1, 1, 1]]
mau: Bước trượt 2 | buoc=2
kiem: 1 <= len(K) <= len(anh) <= 7 and len({len(h) for h in anh}) == 1 and len({len(h) for h in K}) == 1 and len(K[0]) <= len(anh[0]) <= 7 and buoc in (1, 2, 3) :: Ảnh tới 7 × 7, bộ lọc không lớn hơn ảnh, bước 1 tới 3.
ve: bang anh | tu=[(i * buoc + a, j * buoc + b) for a in range(len(K)) for b in range(len(K[0]))] if j is not None else [] | ten=Ảnh, sáng là ô cửa
ve: bang K | ten=Bộ lọc
ve: nhiet ra | o=(i, j) if j is not None else None | ten=Bản đồ đặc trưng
bien: tong
---
#%%
def conv(anh, K, buoc):
    i, j, tong = None, None, None
    cao, rong = (len(anh) - len(K)) // buoc + 1, (len(anh[0]) - len(K[0])) // buoc + 1
    ra = [[0 for _ in range(rong)] for _ in range(cao)]
    for i in range(cao):  #= Trượt xuống từng hàng
        for j in range(rong):  #= Trượt sang từng cột
            tong = 0
            for a in range(len(K)):
                for b in range(len(K[0])):
                    tong += anh[i * buoc + a][j * buoc + b] * K[a][b]  #+ phép nhân
            ra[i][j] = tong  #= Nhân ô cửa với bộ lọc, cộng hết lại  #: Ô cửa ở hàng {i * buoc}, cột {j * buoc}: tổng các tích là {tong}. {"Khớp với mẫu." if tong > 3 else "Ngược với mẫu." if tong < 0 else "Không có gì đáng chú ý."}
    j = None
    return ra  #: Bản đồ {cao} × {rong}. Chỉ {len(K) * len(K[0])} trọng số cho cả ảnh.
:::

Đổi ảnh thành nét ngang: bộ lọc tìm nét dọc im lặng hoàn toàn.

# 5. Tự code: tích chập nhiều kênh
> Viết bằng vòng lặp trước, chạy đúng rồi hãy bỏ bớt vòng lặp.

:::code conv2d
:::

# 6. Trong AI: CNN và MLP cùng số tham số
> Notebook train cả hai rồi dịch ảnh đi một, hai điểm.

:::notebook cnn
:::

Kết quả đã chạy: trên ảnh thường, CNN 98,0%, MLP 96,3%. Dịch ảnh một điểm, CNN còn 71,5%, MLP còn 43,6%. Dịch hai điểm: 42,5% và 13,1%, gần như đoán bừa.

CNN chịu dịch tốt hơn nhiều nhưng **không miễn nhiễm**. Lớp `Linear` cuối vẫn nhớ vị trí. Muốn chắc hơn thì thêm augmentation, hoặc lấy trung bình cả bản đồ trước lớp cuối.

# 7. Lỗi hay gặp
> Hầu hết lỗi của CNN là lỗi shape.

:::hoi loi-1
Ảnh 28 × 28, bộ lọc 5 × 5, không viền, bước 2. In ra gì?
```
n, k, p, s = 28, 5, 0, 2
print((n + 2 * p - k) // s + 1)
```
- [x] 12 :: 23 chia 2 lấy phần nguyên là 11, cộng 1. Cột cuối của ảnh bị bỏ qua, không bộ lọc nào nhìn tới.
- [ ] 14 :: Chỉ đúng khi có viền 2.
- [ ] 24 :: Đó là khi bước bằng 1.
:::

:::hoi loi-2 tay
Đọc ảnh bằng Pillow hay OpenCV được mảng (cao, rộng, 3), đưa thẳng vào `nn.Conv2d(3, 64, 3)`. Chuyện gì xảy ra?
- [ ] Chạy đúng, PyTorch tự nhận ra đâu là kênh màu :: PyTorch muốn kênh đứng trước.
- [x] Lỗi số kênh, hoặc tệ hơn là chạy mà sai :: PyTorch cần (batch, kênh, cao, rộng). Dùng `permute(2, 0, 1)`, đừng dùng `reshape`: reshape cho đúng shape nhưng xáo trộn hết điểm ảnh.
- [ ] Ảnh bị xoay :: Không tự xoay.
:::

# 8. Bài tập
> Bài cuối viết lượt ngược cho tích chập.

:::baitap max-pool kich-thuoc-cnn conv-nguoc
:::

## Làm thêm trên máy: PyTorch thật

Trình duyệt không chạy được PyTorch, nên bài này làm trên máy bạn hoặc trên Colab, không cần GPU. Bạn viết một CNN hai khối có BatchNorm, chạy được với ảnh to nhỏ khác nhau.

1. Tải repo về: `git clone https://github.com/trongngdinh-cpu/tang-duoi`, rồi vào thư mục `bai-tap-pytorch`.
2. Cài: `pip install torch pytest numpy`.
3. Mở [bt03_cnn.py](https://github.com/trongngdinh-cpu/tang-duoi/blob/main/bai-tap-pytorch/bt03_cnn.py), thay từng chỗ `raise NotImplementedError`.
4. Chấm: `pytest tests/test_bt03.py -q`. Test đỏ sẽ nói sai ở đâu bằng tiếng Việt.

Lời giải nằm ở thư mục `loi_giai`. Thử thật ít nhất hai lần rồi hãy mở.

# 9. Kiểm tra
> Nhớ chiếc kính lúp có mẫu.

:::giaithich giai-thich
Lớp tích chập khác lớp nối đầy đủ ở hai điểm nào? Vì sao hai điểm đó hợp với ảnh?
- Mỗi neuron chỉ nhìn một vùng nhỏ, vì các điểm ảnh gần nhau mới liên quan nhau.
- Cùng một bộ lọc dùng cho mọi vị trí, vì vật ở đâu cũng là vật đó.
- Nhờ vậy số tham số rất ít và không phụ thuộc cỡ ảnh.
- Xếp chồng nhiều lớp thì vùng nhìn rộng dần, từ nét tới hình tới vật.
:::

:::hoi kt-1 tay
Conv 3 × 3, vào 16 kênh, ra 32 kênh, có độ lệch. Bao nhiêu tham số?
- [ ] 288 :: Đó là 9 × 32, quên 16 kênh vào.
- [x] 4 640 :: 9 × 16 × 32 + 32.
- [ ] Tùy cỡ ảnh :: Không bao giờ tùy cỡ ảnh.
:::
