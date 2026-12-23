def nhuan(nam):
    if nam % 400 == 0:  #: Trường hợp đặc biệt nhất hỏi đầu tiên. Qua được đây thì không phải lo về số 400 nữa.
        return True
    return nam % 4 == 0 and nam % 100 != 0  #: Trả thẳng kết quả phép so, không cần `if ... return True else return False`.
