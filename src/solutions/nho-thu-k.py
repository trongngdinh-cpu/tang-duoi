class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def nho_thu_k(goc, k):
    st, nut = [], goc
    while True:
        while nut:
            st.append(nut)
            nut = nut.left
        nut = st.pop()
        k -= 1
        if k == 0:
            return nut.val
        nut = nut.right
