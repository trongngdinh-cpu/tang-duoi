from statistics import mean, median

def baseline(train, test):
    tv, tb = median(train), mean(train)
    return mean(abs(y - tv) for y in test), mean((y - tb) ** 2 for y in test) ** 0.5
