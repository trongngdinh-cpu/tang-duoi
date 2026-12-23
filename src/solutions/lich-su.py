def log(commits, dau):
    ra = []
    while dau is not None:  #: Đi ngược từ commit mới nhất về commit đầu tiên. Lịch sử Git là một linked list.
        ra.append(commits[dau]["tin"])
        dau = commits[dau]["truoc"]
    return ra
