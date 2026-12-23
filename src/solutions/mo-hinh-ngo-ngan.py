from collections import Counter

def co_so(y):
    nhan, dem = Counter(y).most_common(1)[0]  #: Lúc nào cũng đoán nhãn hay gặp nhất, không cần nhìn dữ liệu. Mô hình của bạn mà không hơn con số này thì chưa học được gì.
    return nhan, dem / len(y)
