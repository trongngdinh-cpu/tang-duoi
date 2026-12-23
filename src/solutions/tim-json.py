import json

def tim(chu):
    d = json.JSONDecoder()
    for i, c in enumerate(chu):
        if c in "{[":
            try:
                return d.raw_decode(chu, i)[0]  #: `raw_decode` đọc đúng một giá trị rồi dừng, kệ phần chữ phía sau.
            except json.JSONDecodeError:  #: Dấu ngoặc này không mở ra JSON thì thử dấu ngoặc kế tiếp.
                pass
    return None
