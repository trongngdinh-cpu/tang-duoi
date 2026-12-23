def hop_le(s):
    cap, st = {")": "(", "]": "[", "}": "{"}, []  #: Dict tra từ dấu đóng ra dấu mở, và stack rỗng.
    for c in s:
        if c not in cap:  #: Không phải dấu đóng thì là dấu mở.
            st.append(c)
        elif not st or st.pop() != cap[c]:  #: Gặp dấu đóng mà stack rỗng, hoặc cái lấy ra không khớp, đều là sai. `or` hỏi `not st` trước nên `pop` không bao giờ chạy trên stack rỗng.
            return False
    return not st  #: Còn sót dấu mở nào thì cũng sai.
