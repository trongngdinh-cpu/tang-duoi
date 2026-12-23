"""Đưa mọi cách gõ về một dạng để so."""
import unicodedata


def khong_dau(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower().replace("đ", "d"))
    return " ".join("".join(c for c in s if not unicodedata.combining(c)).split())


def chuan(s: str) -> str:
    return " ".join(unicodedata.normalize("NFC", s.lower()).split())
