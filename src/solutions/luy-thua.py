def luy_thua(a, n):
    if n == 0:
        return 1
    nua = luy_thua(a, n // 2)  #: Tính nửa số mũ **một lần** rồi dùng lại. Gọi `luy_thua` hai lần ở dòng dưới thì mất hết lợi ích chia đôi.
    if n % 2 == 0:
        return nua * nua
    return nua * nua * a  #: Mũ lẻ thì chia đôi bị hụt mất một, nhân bù thêm `a`.
