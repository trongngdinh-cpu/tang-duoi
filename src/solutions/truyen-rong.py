from itertools import zip_longest  #: Như `zip` nhưng đi hết dãy dài hơn, thiếu thì điền giá trị cho sẵn.

def shape_chung(a, b):
    ra = []
    for x, y in zip_longest(reversed(a), reversed(b), fillvalue=1):  #: So **từ bên phải** nên phải đảo ngược cả hai. Thiếu chiều thì coi như 1.
        if x != y and x != 1 and y != 1:  #: Khác nhau mà không bên nào là 1 thì không ghép được.
            return None
        ra.append(y if x == 1 else x)  #: Lấy số không phải 1.
    return tuple(reversed(ra))  #: Đảo lại về thứ tự bình thường.
