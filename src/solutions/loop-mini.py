import heapq


def chay(viec):
    dang_ngu, xong, so = [], [], 0
    for ten, g in viec.items():
        heapq.heappush(dang_ngu, (0, so, ten, g))  #: Heap xếp theo giờ thức dậy. `so` đứng giữa để hai việc cùng giờ thì cái vào trước ra trước, và để Python không bao giờ phải so hai generator với nhau.
        so += 1
    while dang_ngu:
        gio, _, ten, g = heapq.heappop(dang_ngu)  #: Lấy việc thức dậy sớm nhất.
        try:
            heapq.heappush(dang_ngu, (gio + next(g), so, ten, g))  #: `next(g)` cho nó chạy tới lần ngủ kế tiếp và trả về số giây muốn ngủ. Hẹn giờ mới rồi bỏ lại vào heap.
            so += 1
        except StopIteration:  #: Generator chạy hết thì ném lỗi này. Đó là dấu hiệu việc đã xong.
            xong.append((gio, ten))
    return xong
