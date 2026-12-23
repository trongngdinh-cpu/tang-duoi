class Heap:
    def __init__(self):
        self.a = []

    def them(self, x):
        a = self.a
        a.append(x)  #: Đặt vào chỗ trống đầu tiên, tức cuối mảng.
        i = len(a) - 1
        while i and a[(i - 1) // 2] > a[i]:  #: Chưa tới gốc (`i` khác 0), và cha lớn hơn mình.
            cha = (i - 1) // 2
            a[i], a[cha] = a[cha], a[i]  #: Đổi chỗ, rồi theo dõi tiếp từ vị trí mới.
            i = cha

    def lay(self):
        a = self.a
        if not a:
            raise IndexError("heap rỗng")
        nho, cuoi = a[0], a.pop()  #: Giữ gốc để trả về, và lấy phần tử cuối ra khỏi mảng.
        if a:  #: Lấy xong mà mảng rỗng thì không còn gì để xếp lại.
            a[0], i = cuoi, 0  #: Đưa phần tử cuối lên gốc, bắt đầu cho chìm.
            while True:
                c = 2 * i + 1  #: Con trái.
                if c + 1 < len(a) and a[c + 1] < a[c]:  #: Có con phải và nó nhỏ hơn thì chọn con phải.
                    c += 1
                if c >= len(a) or a[i] <= a[c]:  #: Không còn con, hoặc đã nhỏ hơn cả hai con: đúng chỗ rồi.
                    break
                a[i], a[c] = a[c], a[i]  #: Đổi với con nhỏ hơn rồi chìm tiếp.
                i = c
        return nho

    def nho_nhat(self):
        return self.a[0]  #: Xem mà không lấy, O(1).

    def __len__(self):
        return len(self.a)
