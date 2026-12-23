import random

def nho_list(a):
    if len(a) >= 2:
        n = len(a) // 2
        yield a[n:]  #: Thử bỏ hẳn một nửa trước, vì cách này thu nhỏ nhanh nhất.
        yield a[:n]
    for i in range(len(a)):
        yield a[:i] + a[i + 1:]  #: Rồi thử bỏ từng phần tử.
    for i, x in enumerate(a):
        if x:
            yield a[:i] + [0] + a[i + 1:]  #: Rồi thử đổi từng số về 0, hoặc về một nửa.
            if int(x / 2):
                yield a[:i] + [int(x / 2)] + a[i + 1:]


def kiem(tinh_chat, sinh, thu_nho, lan=200, hat=0):
    def thu(x):
        try:
            return not tinh_chat(x), None  #: Trả về (có hỏng không, lỗi gì). Hàm ném lỗi cũng tính là hỏng.
        except Exception as e:
            return True, f"{type(e).__name__}: {e}"

    rng = random.Random(hat)
    for i in range(1, lan + 1):
        goc = sinh(rng)  #: Sinh một đầu vào ngẫu nhiên.
        hong, loi = thu(goc)
        if not hong:
            continue
        x, con = goc, 1000  #: Tìm được ca hỏng: bắt đầu thu nhỏ, tối đa 1000 lần thử.
        while True:
            for y in thu_nho(x):
                if con == 0:
                    break
                con -= 1
                h, l = thu(y)
                if h:  #: Bản nhỏ hơn vẫn hỏng thì lấy nó, rồi thu nhỏ tiếp từ đầu.
                    x, loi = y, l
                    break
            else:
                break
            if con == 0:
                break
        return {"ca": x, "goc": goc, "lan": i, "loi": loi}  #: Trả cả ca đã thu nhỏ lẫn ca gốc.
    return None
