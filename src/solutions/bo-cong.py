def cong_bit(a, b, nho, neuron):
    moi = neuron([1, 1, 1], [a, b, nho], -1.5)
    return neuron([1, 1, 1, -2], [a, b, nho, moi], -0.5), moi
