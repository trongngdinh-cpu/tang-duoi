def log(commits, dau):
    ra = []
    while dau is not None:
        ra.append(commits[dau]["tin"])
        dau = commits[dau]["truoc"]
    return ra
