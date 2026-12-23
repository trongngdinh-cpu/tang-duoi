def co_chung(a, b):
    trong_b = set(b)  #: Xếp `b` vào set một lần, tốn O(m). Trả bằng bộ nhớ.
    return any(x in trong_b for x in a)  #: Mỗi câu hỏi `x in trong_b` là O(1), nên cả dòng là O(n). `any` dừng ngay khi thấy cái đầu tiên đúng. Tổng cộng O(n + m) thay vì O(n × m) nếu hỏi thẳng trên list.
