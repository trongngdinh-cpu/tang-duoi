import re

def cat(md, toi_da):
    muc, phan, code = [], [], False  #: Đường dẫn đề mục hiện tại, danh sách các phần, và đang ở trong khối code hay không.
    for dong in md.split("\n"):
        if dong.strip().startswith("```"):
            code = not code  #: Dấu ba nháy bật tắt trạng thái. Trong khối code, dấu `#` là chú thích chứ không phải đề mục.
        m = None if code else re.match(r"(#{1,3})\s+(.+)", dong)
        if m:
            muc = [x for x in muc if x[0] < len(m[1])] + [(len(m[1]), m[2].strip())]  #: Gặp đề mục cấp 2 thì bỏ mọi đề mục cấp 2 và 3 cũ, giữ cấp 1.
            phan.append((" > ".join(t for _, t in muc), []))  #: Mở phần mới, kèm đường dẫn đầy đủ.
        else:
            if not phan:
                phan.append(("", []))
            phan[-1][1].append(dong)
    ra = []
    for duong, dong in phan:
        manh = []
        for i, d in enumerate(x.strip() for x in re.split(r"\n\s*\n", "\n".join(dong)) if x.strip()):  #: Trong mỗi phần: tách theo đoạn văn, tức là chỗ có dòng trống.
            if len(d.split()) <= toi_da:
                manh.append((i, d))
                continue
            for c in re.split(r"(?<=[.!?])\s+", d):  #: Đoạn văn còn to thì tách theo câu.
                tu = c.split()
                manh += [(i, c)] if len(tu) <= toi_da else [(i, " ".join(tu[j:j + toi_da])) for j in range(0, len(tu), toi_da)]  #: Câu mà còn to thì đành cắt theo số từ.
        cu = None
        for i, c in manh:
            if cu is not None and len(ra[-1][1].split()) + len(c.split()) <= toi_da:  #: Ghép các mảnh nhỏ liền nhau lại cho tới khi gần đầy, nhưng không bao giờ ghép qua đề mục khác.
                ra[-1] = duong, ra[-1][1] + ("\n\n" if i != cu else " ") + c
            else:
                ra.append((duong, c))
            cu = i
    return ra
