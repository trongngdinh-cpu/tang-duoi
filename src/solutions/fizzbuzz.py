def fizzbuzz(n):
    ra = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            ra.append("FizzBuzz")
        elif i % 3 == 0:
            ra.append("Fizz")
        elif i % 5 == 0:
            ra.append("Buzz")
        else:
            ra.append(i)
    return ra
