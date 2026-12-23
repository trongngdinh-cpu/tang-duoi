def goc(span):
    theo_id = {s["id"]: s for s in span}
    tu_con = {(s["cha"], s["loi"]) for s in span if s["loi"] is not None}

    def duong(s):
        d = []
        while s:
            d.append(s["ten"])
            s = theo_id.get(s["cha"])
        return d[::-1]

    hong = [s for s in span if s["loi"] is not None and (s["id"], s["loi"]) not in tu_con]  #: Lỗi được truyền từ con lên cha. Ai hỏng mà không có con nào cùng lỗi đó thì chính là nơi bắt đầu.
    return [duong(s) for s in sorted(hong, key=lambda s: (s["dau"], s["id"]))]
