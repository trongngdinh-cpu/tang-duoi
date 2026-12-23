def trung_binh(*so):  #: Dấu `*` gom mọi đối số thành một tuple tên `so`.
    if not so:  #: Không đưa số nào thì tuple rỗng, chia sẽ lỗi. Chặn trước.
        return 0
    return sum(so) / len(so)
