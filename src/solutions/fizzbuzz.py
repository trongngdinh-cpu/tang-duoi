def fizzbuzz(n):
    ra = []
    for i in range(1, n + 1):
        if i % 15 == 0:  #: Chia hết cho 15 phải hỏi **trước**. Để nó xuống dưới thì số 15 bị nhánh chia hết cho 3 nhận mất.
            ra.append("FizzBuzz")
        elif i % 3 == 0:
            ra.append("Fizz")
        elif i % 5 == 0:
            ra.append("Buzz")
        else:
            ra.append(i)
    return ra
