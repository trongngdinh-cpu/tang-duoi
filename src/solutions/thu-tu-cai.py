def thu_tu(can):
    da_cai = []
    while len(da_cai) < len(can):
        duoc = [p for p in can if p not in da_cai and all(q in da_cai for q in can[p])]  #: Các package cài được lúc này: chưa cài, và mọi thứ nó cần đã cài xong.
        if not duoc:  #: Còn package chưa cài mà không cái nào cài được thì chúng đang chờ nhau thành vòng.
            return None
        da_cai.append(min(duoc))  #: `min` để cùng dữ liệu thì luôn ra cùng thứ tự.
    return da_cai
