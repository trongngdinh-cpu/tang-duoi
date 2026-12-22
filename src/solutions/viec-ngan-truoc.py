def cho_trung_binh(viec):
    if not viec:
        return 0
    gio = cho = 0
    for t in sorted(viec):
        cho += gio
        gio += t
    return cho / len(viec)
