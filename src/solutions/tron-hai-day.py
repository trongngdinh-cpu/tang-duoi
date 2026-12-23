def tron(a, b):
    ra, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:  #: `<=` lấy bên trái trước khi bằng nhau, để các phần tử bằng nhau giữ đúng thứ tự cũ.
            ra.append(a[i])
            i += 1
        else:
            ra.append(b[j])
            j += 1
    return ra + a[i:] + b[j:]  #: Một bên đã hết, phần đuôi của bên kia vốn đã xếp nên nối thẳng vào.
