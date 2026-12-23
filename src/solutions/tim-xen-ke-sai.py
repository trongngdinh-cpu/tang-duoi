def xen_ke(a, b):
    if not a or not b:
        return [a + b]
    return [[a[0]] + r for r in xen_ke(a[1:], b)] + [[b[0]] + r for r in xen_ke(a, b[1:])]  #: Bước đầu tiên chỉ có thể là của a hoặc của b. Chọn một bên, phần còn lại giao cho chính hàm này. Hai chuỗi 10 bước đã có 184 756 cách xen kẽ, nên không ai thử tay hết được.
