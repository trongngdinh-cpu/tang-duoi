def cua_so(ids, T, buoc=None):
    return [(ids[i:i + T], ids[i + 1:i + T + 1]) for i in range(0, len(ids) - T, buoc or T)]  #: Đáp án là chính dãy đó dịch đi một chữ. Một đoạn dài T cho ra T câu hỏi cùng lúc.
