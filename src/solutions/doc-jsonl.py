import json


def doc(ten, can):
    tot, hong = [], []
    with open(ten, encoding="utf-8") as f:
        for so, dong in enumerate(f, start=1):
            if not dong.strip():
                continue
            try:  #: Chỉ bọc đúng dòng có thể hỏng. Bọc cả vòng lặp thì một dòng hỏng làm mất hết phần sau.
                m = json.loads(dong)
            except json.JSONDecodeError:
                hong.append(so)  #: Nhớ số dòng, không chỉ đếm. Có số dòng thì mới mở file ra xem được nó hỏng thế nào.
                continue
            if isinstance(m, dict) and all(k in m for k in can):  #: `json.loads("5")` cũng hợp lệ mà ra số 5, nên phải kiểm là dict trước khi hỏi trường.
                tot.append(m)
            else:
                hong.append(so)
    return tot, hong
