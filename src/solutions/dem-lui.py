def dem_lui(n):
    while n > 0:
        yield n  #: `yield` đưa ra một số rồi **dừng lại tại đây**, chờ lần hỏi sau mới chạy tiếp dòng dưới.
        n -= 1
