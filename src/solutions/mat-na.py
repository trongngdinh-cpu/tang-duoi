import numpy as np

def mat_na(dai, T):
    that = np.arange(T) < np.asarray(dai)[:, None]  #: Vị trí nào là chữ thật, vị trí nào là đệm.
    m = np.tril(np.ones((T, T), bool)) & that[:, None, :] & that[:, :, None]  #: Ba điều kiện: chỉ nhìn về trước, nhìn vào chữ thật, và chính mình cũng là chữ thật.
    return m | (np.eye(T, dtype=bool) & ~that[:, :, None])  #: Hàng của ô đệm mà cấm hết thì softmax ra `nan`. Cho nó nhìn chính nó, kết quả đằng nào cũng bị bỏ.
