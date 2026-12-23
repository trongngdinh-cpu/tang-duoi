from statistics import mean, median

def baseline(train, test):
    tv, tb = median(train), mean(train)  #: Trung vị làm MAE nhỏ nhất, trung bình làm RMSE nhỏ nhất. Mỗi thước đo có một baseline riêng.
    return mean(abs(y - tv) for y in test), mean((y - tb) ** 2 for y in test) ** 0.5  #: Hai con số lấy từ **train**, chỉ chấm trên test.
