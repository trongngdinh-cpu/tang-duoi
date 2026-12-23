def them(tai_lieu, doan, viet, toi_da=50):
    ra = []
    for d in doan:
        prompt = f"<tai_lieu>\n{tai_lieu}\n</tai_lieu>\n<doan>\n{d}\n</doan>\nViết 1 tới 2 câu giới thiệu đoạn này nằm ở đâu và nói về gì trong tài liệu."  #: Đưa cả tài liệu và một đoạn cho LLM, nhờ viết lời giới thiệu cho đoạn đó.
        try:
            gt = " ".join(viet(prompt).split()[:toi_da])
        except Exception:
            gt = ""  #: Lỗi thì dùng đoạn gốc, việc này chỉ là làm thêm cho tốt hơn.
        ra.append(f"{gt}\n\n{d}" if gt else d)  #: Lời giới thiệu đứng trước, nên cả tìm theo chữ lẫn tìm theo nghĩa đều hưởng lợi.
    return ra
