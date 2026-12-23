def chung(a, b):
    return sorted(set(a) & set(b))  #: `&` lấy phần có ở cả hai set. Đổi sang set tốn O(n) một lần, sau đó mỗi lần tra gần như miễn phí. Set không có thứ tự nên phải `sorted` ở cuối.
