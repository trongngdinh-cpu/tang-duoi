from hoi_tai_lieu.cat import cat

MD = """Mở đầu.

# Quy chế

Câu một.
Câu hai.

## Học phí

Nộp trước 15/9.

```python
# đây không phải đề mục

x = 1
```

## Thi

Mang thẻ.

# Khác

Hết."""


def test_theo_de_muc():
    d = cat("a.md", MD); assert [(x.muc, x.dong) for x in d] == [("", 1), ("Quy chế", 5), ("Quy chế > Học phí", 10), ("Quy chế > Thi", 20), ("Khác", 24)]
    assert d[1].chu == "Câu một.\nCâu hai." and "# đây không phải đề mục\n\nx = 1" in d[2].chu and d[2].de_nhung.startswith("Quy chế > Học phí\nNộp")


def test_muc_dai_thi_chia():
    d = cat("a.md", "# A\n\n" + "\n\n".join(f"đoạn {i} " + "từ " * 48 for i in range(10)), 180)
    assert len(d) == 4 and all(len(x.chu.split()) <= 180 for x in d) and d[1].dong == 9 and d[1].chu.startswith("đoạn 3")
    assert len(cat("a.md", "từ " * 500, 180)) == 1, "một khối quá dài thì đứng riêng, không cắt giữa câu"


def test_ma_theo_noi_dung():
    a, b = cat("a.md", MD), cat("a.md", "Thêm một dòng đầu file.\n\n" + MD)
    assert {x.ma for x in a[1:]} <= {x.ma for x in b} and a[1].dong != b[1].dong and cat("b.md", MD)[1].ma != a[1].ma
