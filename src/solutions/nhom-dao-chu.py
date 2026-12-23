def nhom(tu):
    nhom_theo = {}
    for t in tu:
        key = "".join(sorted(t))  #: Các từ đảo chữ của nhau, xếp chữ cái lại thì giống hệt nhau. Đó là chìa khóa chung của cả nhóm.
        if key not in nhom_theo:
            nhom_theo[key] = []
        nhom_theo[key].append(t)
    return list(nhom_theo.values())  #: Dict nhớ thứ tự thêm vào, nên các nhóm ra đúng thứ tự gặp lần đầu.
