def cong(ten):
    return {"and": (1, 1, -1.5), "or": (1, 1, -0.5), "nand": (-1, -1, 1.5), "nor": (-1, -1, 0.5)}.get(ten)  #: Hai số đầu là mỗi input kéo mạnh cỡ nào, số thứ ba quyết định cần bao nhiêu mới bật. AND cần cả hai (2 > 1.5), OR chỉ cần một (1 > 0.5).
