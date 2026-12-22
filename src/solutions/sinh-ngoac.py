def sinh(n):
    ra = []

    def thu(s, mo, dong):
        if dong == n:
            ra.append(s)
            return
        if mo < n:
            thu(s + "(", mo + 1, dong)
        if dong < mo:
            thu(s + ")", mo, dong + 1)

    thu("", 0, 0)
    return ra
