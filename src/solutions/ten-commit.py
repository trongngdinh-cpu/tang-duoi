import re

def phan_loai(tin):
    m = re.fullmatch(r"(feat|fix|docs|test|refactor)(?:\(([^)]+)\))?(!?): (.+)", tin)  #: `fullmatch` đòi khớp cả chuỗi. `(?:...)?` là phần có thể vắng mặt, và `(!?)` luôn khớp, có dấu chấm than hoặc rỗng.
    return (m[1], m[2], m[3] == "!", m[4]) if m else None
