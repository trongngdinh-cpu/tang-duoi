def thang(n, boc):
    duoc = [False]  #: `duoc[k]` là: còn `k` viên thì người sắp đi có thắng không. Còn 0 viên thì không bốc được, thua.
    for k in range(1, n + 1):
        duoc.append(any(b <= k and not duoc[k - b] for b in boc))  #: Thắng khi có **một** cách bốc đẩy đối thủ vào thế thua. Các thế nhỏ hơn đã tính xong từ trước.
    return duoc[n]
