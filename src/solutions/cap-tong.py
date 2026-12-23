def dem_cap(ds, k):
    da_gap, dem = {}, 0
    for x in ds:
        dem += da_gap.get(k - x, 0)  #: Ghép `x` với mọi số đã gặp trước đó. Tra dict là O(1), nên cả bài là O(n) thay vì O(n²).
        da_gap[x] = da_gap.get(x, 0) + 1  #: Ghi `x` **sau** khi đã đếm, để nó không ghép với chính nó.
    return dem
