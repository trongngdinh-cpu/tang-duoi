def cap_nhat(md, muc, dong, toi_da=5):
    so, ten = {}, None
    for d in md.splitlines():
        if d.startswith("## "):
            ten = d[3:].strip()
            so[ten] = []
        elif d.startswith("- "):
            so[ten].append(d[2:].strip())
    dong = dong.strip()
    so[muc] = ([d for d in so.get(muc, []) if d.lower() != dong.lower()] + [dong])[-toi_da:]
    return "\n\n".join("\n".join([f"## {t}"] + [f"- {d}" for d in ds]) for t, ds in so.items())
