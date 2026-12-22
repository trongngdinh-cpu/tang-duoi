giay = int(input())
gio = giay // 3600
con_lai = giay % 3600
phut = con_lai // 60
giay = con_lai % 60
print(f"{gio} giờ {phut} phút {giay} giây")
