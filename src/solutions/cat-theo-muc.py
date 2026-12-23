import re

def cat(md, toi_da):
    muc, phan, code = [], [], False
    for dong in md.split("\n"):
        if dong.strip().startswith("```"):
            code = not code
        m = None if code else re.match(r"(#{1,3})\s+(.+)", dong)
        if m:
            muc = [x for x in muc if x[0] < len(m[1])] + [(len(m[1]), m[2].strip())]
            phan.append((" > ".join(t for _, t in muc), []))
        else:
            if not phan:
                phan.append(("", []))
            phan[-1][1].append(dong)
    ra = []
    for duong, dong in phan:
        manh = []
        for i, d in enumerate(x.strip() for x in re.split(r"\n\s*\n", "\n".join(dong)) if x.strip()):
            if len(d.split()) <= toi_da:
                manh.append((i, d))
                continue
            for c in re.split(r"(?<=[.!?])\s+", d):
                tu = c.split()
                manh += [(i, c)] if len(tu) <= toi_da else [(i, " ".join(tu[j:j + toi_da])) for j in range(0, len(tu), toi_da)]
        cu = None
        for i, c in manh:
            if cu is not None and len(ra[-1][1].split()) + len(c.split()) <= toi_da:
                ra[-1] = duong, ra[-1][1] + ("\n\n" if i != cu else " ") + c
            else:
                ra.append((duong, c))
            cu = i
    return ra
