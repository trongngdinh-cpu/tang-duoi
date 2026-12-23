import numpy as np

def xuong_doc(grad, w, lr, buoc=1000, dung=1e-8):
    for k in range(buoc):
        g = grad(w)  #: Hỏi độ dốc tại chỗ đang đứng.
        if np.linalg.norm(g) < dung:  #: Gần như bằng phẳng: tới nơi rồi, trả về luôn cả số bước đã đi.
            return w, k
        w = w - lr * g  #: Tạo mảng mới, không viết `w -= ...`, vì cách đó sẽ sửa luôn mảng của người gọi.
        if not np.isfinite(w).all():  #: Phát hiện nổ sớm và nói rõ phải làm gì.
            raise OverflowError(f"nổ sau {k + 1} bước, hãy giảm learning rate")
    return w, buoc  #: Hết số bước cho phép mà chưa phẳng.
