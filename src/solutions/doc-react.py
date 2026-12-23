import re

def doc(chu):
    m = re.search(r"^\s*(action|final answer)\s*:[ \t]*", chu, re.I | re.M)  #: Tìm dòng `Action:` hoặc `Final Answer:` nào tới trước.
    if not m:
        raise ValueError("không có Action hay Final Answer")
    nghi = re.sub(r"^\s*thought\s*:\s*", "", chu[:m.start()], flags=re.I).strip()
    if m[1].lower() != "action":
        return nghi, None, chu[m.end():].strip()
    a = re.match(r"([\w.]+)\s*\[(.*)\]", chu[m.end():].split("\n")[0])  #: Chỉ đọc đúng dòng đầu sau `Action:`. Phần sau đó có thể là kết quả mà model tự bịa.
    if not a:
        raise ValueError("Action phải có dạng ten[đối số]")  #: Sai dạng thì nói luôn dạng đúng là gì.
    return nghi, a[1], a[2]
