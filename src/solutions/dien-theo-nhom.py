import pandas as pd

def dien(df, nhom, cot):
    return df[cot].fillna(df.groupby(nhom)[cot].transform("median")).fillna(df[cot].median())
