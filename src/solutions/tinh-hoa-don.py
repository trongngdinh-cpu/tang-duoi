from collections import defaultdict

def hoa_don(log, gia):
    viec = defaultdict(float)
    for e in log:
        viec[e["viec"]] += sum(n * g for n, g in zip((e["vao"], e["cache"], e["ra"]), gia[e["model"]])) / 1e6  #: Mỗi lượt gọi có ba loại token, mỗi loại một giá.
    tong = sum(viec.values())
    ds = sorted(viec.items(), key=lambda x: (-x[1], x[0]))  #: Việc tốn nhất lên đầu: đó là chỗ đáng sửa trước.
    return round(tong, 4), [(v, round(t, 4), round(100 * t / tong, 1) if tong else 0.0) for v, t in ds]
