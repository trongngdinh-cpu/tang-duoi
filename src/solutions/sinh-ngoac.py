def sinh(n):
    ra = []

    def thu(s, mo, dong):
        if dong == n:
            ra.append(s)
            return
        if mo < n:  #: Còn dấu mở thì mở được.
            thu(s + "(", mo + 1, dong)
        if dong < mo:  #: Chỉ đóng khi đang có dấu mở chưa đóng. Nhờ hai điều kiện này, chuỗi sai không bao giờ được sinh ra, khỏi phải kiểm lại ở cuối.
            thu(s + ")", mo, dong + 1)

    thu("", 0, 0)
    return ra
