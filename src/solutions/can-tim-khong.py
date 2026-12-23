CHAO = {"xin chào", "chào bạn", "chào", "hi", "hello", "cảm ơn", "cảm ơn bạn", "cảm ơn nhé", "ok", "tạm biệt"}
NOI = ("thế còn", "còn", "vậy", "thế", "nó", "cái đó", "cái này")

def duong(cau, lich_su):
    c = " ".join(cau.lower().strip(" .,!?…").split())
    if c in CHAO:  #: Câu chào thì không phải đi tìm gì cả.
        return "chao"
    if lich_su and (len(c.split()) <= 3 or any(c == d or c.startswith(d + " ") for d in NOI)):  #: Câu quá ngắn hoặc mở đầu bằng "thế còn" thì chỉ có nghĩa khi đọc cùng câu trước.
        return "noi tiep"
    return "tim"
