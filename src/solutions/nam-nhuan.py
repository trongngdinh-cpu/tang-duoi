def nhuan(nam):
    if nam % 400 == 0:
        return True
    return nam % 4 == 0 and nam % 100 != 0
