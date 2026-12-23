import numpy as np

def gradient(f, w, h=1e-5):
    w = np.array(w, dtype=float)  #: Chép ra bản riêng, vì bên dưới sẽ sửa từng phần tử.
    g = np.zeros_like(w)  #: Gradient cùng shape với `w`.
    for i in np.ndindex(w.shape):  #: Đi qua mọi vị trí, `w` có bao nhiêu chiều cũng được.
        cu = w[i]  #: Nhớ giá trị gốc.
        w[i] = cu + h  #: Nhích một biến lên, các biến khác giữ yên.
        cao = f(w)
        w[i] = cu - h  #: Rồi nhích xuống.
        thap = f(w)
        w[i] = cu  #: **Trả lại như cũ** trước khi sang biến kế. Quên dòng này là mọi kết quả sau đều sai.
        g[i] = (cao - thap) / (2 * h)  #: Độ dốc theo riêng biến này. Mỗi biến tốn hai lần gọi `f`, nên với 7 tỷ biến thì không làm nổi. Đó là lý do cần backpropagation.
    return g
