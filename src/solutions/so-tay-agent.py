def cap_nhat(md, muc, dong, toi_da=5):
    so_tay, ten = {}, None
    for d in md.splitlines():
        if d.startswith("## "):
            ten = d[3:].strip()
            so_tay[ten] = []
        elif d.startswith("- "):
            so_tay[ten].append(d[2:].strip())
    dong = dong.strip()
    so_tay[muc] = ([d for d in so_tay.get(muc, []) if d.lower() != dong.lower()] + [dong])[-toi_da:]  #: Ghi trùng thì dời xuống cuối chứ không thêm dòng mới. Giữ vài dòng gần nhất, vì cuốn sổ dài thì model đọc không kỹ.
    return "\n\n".join("\n".join([f"## {t}"] + [f"- {d}" for d in ds]) for t, ds in so_tay.items())
