import heapq

class HangCongBang:
    def __init__(self, trong_so=None):
        self.w, self.V, self.cuoi, self.h, self.stt = trong_so or {}, 0.0, {}, [], 0

    def them(self, khach, viec, nang=1):
        dau = max(self.V, self.cuoi.get(khach, 0.0))
        cuoi = self.cuoi[khach] = dau + nang / self.w.get(khach, 1)
        heapq.heappush(self.h, (round(cuoi, 9), self.stt, dau, khach, viec))
        self.stt += 1

    def lay(self):
        if not self.h:
            return None
        _, _, dau, khach, viec = heapq.heappop(self.h)
        self.V = max(self.V, dau)
        return khach, viec

    def __len__(self):
        return len(self.h)
