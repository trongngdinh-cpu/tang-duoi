def doi(giay):
    gio = giay // 3600
    phut = giay % 3600 // 60
    return f"{gio}:{phut:02}:{giay % 60:02}"
