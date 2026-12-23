def cat(token, N, O):
    if not 0 <= O < N:
        raise ValueError("cần 0 <= chồng < cỡ")
    if not token:
        return []
    ra, i = [], 0
    while True:
        ra.append((i, token[i:i + N]))
        if i + N >= len(token):
            return ra
        i += N - O
