import pandas as pd

def dien(df, nhom, cot):
    return df[cot].fillna(df.groupby(nhom)[cot].transform("median")).fillna(df[cot].median())  #: `transform` trả về đủ số dòng như cũ nên điền thẳng vào được. Nhóm nào thiếu sạch thì lùi về trung vị chung.
