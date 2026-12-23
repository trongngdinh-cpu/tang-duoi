from math import comb

def so(model, cu, moi, de, cham):
    def dung(tao, x, d):
        try:
            return bool(cham(model(tao(x)), d))  #: Chạy model với prompt, đưa cho hàm chấm.
        except Exception:  #: Một câu làm chương trình lỗi thì tính là sai, không làm hỏng cả lượt so.
            return False

    a = [dung(cu, x, d) for x, d in de]  #: Cùng một bộ đề cho cả hai prompt.
    b = [dung(moi, x, d) for x, d in de]
    sua = [i for i, (c, m) in enumerate(zip(a, b)) if m and not c]  #: Những câu bản cũ sai mà bản mới đúng.
    hong = [i for i, (c, m) in enumerate(zip(a, b)) if c and not m]  #: Những câu bản cũ đúng mà bản mới **làm hỏng**. Danh sách này quan trọng nhất để đọc.
    n, k = len(sua) + len(hong), min(len(sua), len(hong))  #: Chỉ những câu đổi kết quả mới nói lên điều gì.
    p = min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0  #: Kiểm định McNemar: nếu hai bản ngang nhau thì đổi theo chiều nào cũng như tung đồng xu.
    return {"cu": round(sum(a) / len(de), 3), "moi": round(sum(b) / len(de), 3), "sua": sua, "hong": hong, "p": round(p, 4)}
