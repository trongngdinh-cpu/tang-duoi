class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def nho_thu_k(goc, k):
    st, nut = [], goc
    while True:
        while nut:  #: Đi hết sang trái, vì số nhỏ nhất nằm ở đó.
            st.append(nut)
            nut = nut.left
        nut = st.pop()  #: Lấy ra theo đúng thứ tự tăng dần. Tới số thứ k thì dừng, không phải đi hết cây.
        k -= 1
        if k == 0:
            return nut.val
        nut = nut.right  #: Xong nút này thì tới các số lớn hơn nó một chút, nằm bên phải.
