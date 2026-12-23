import re
import unicodedata

def chuan_hoa(s):
    s = re.sub("[\u200b\ufeff]", "", unicodedata.normalize("NFC", s).lower())
    return re.findall(r"\d+(?:[.,]\d+)*|[^\W\d_]+", s)
