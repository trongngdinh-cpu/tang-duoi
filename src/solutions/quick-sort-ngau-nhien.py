import random

def sap(ds):
    if len(ds) < 2:
        return ds[:]
    moc = random.choice(ds)  #: Mốc ngẫu nhiên thì không ai chuẩn bị trước được dữ liệu xấu. Luôn lấy phần tử đầu thì dãy đã xếp sẵn sẽ rơi vào O(n²).
    return sap([x for x in ds if x < moc]) + [x for x in ds if x == moc] + sap([x for x in ds if x > moc])  #: Gom riêng các số **bằng** mốc. Thiếu nhóm này thì dãy toàn số giống nhau sẽ đệ quy mãi.
