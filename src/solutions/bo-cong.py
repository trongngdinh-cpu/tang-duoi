def cong_bit(a, b, nho, neuron):
    moi = neuron([1, 1, 1], [a, b, nho], -1.5)  #: Nhớ sang cột sau khi có ít nhất hai số 1.
    return neuron([1, 1, 1, -2], [a, b, nho, moi], -0.5), moi  #: Số nhớ kéo xuống 2, nên bit tổng bật khi có đúng một hoặc cả ba số 1. Một neuron không làm được việc này, phải mượn neuron trước.
