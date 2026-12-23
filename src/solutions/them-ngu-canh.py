def them(tai_lieu, doan, viet, toi_da=50):
    ra = []
    for d in doan:
        prompt = f"<tai_lieu>\n{tai_lieu}\n</tai_lieu>\n<doan>\n{d}\n</doan>\nViết 1 tới 2 câu giới thiệu đoạn này nằm ở đâu và nói về gì trong tài liệu."
        try:
            gt = " ".join(viet(prompt).split()[:toi_da])
        except Exception:
            gt = ""
        ra.append(f"{gt}\n\n{d}" if gt else d)
    return ra
