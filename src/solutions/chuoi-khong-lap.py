def dai_nhat(s):
    trong, trai, tot = set(), 0, 0  #: Tập chữ đang ở trong cửa sổ, đầu trái, và kết quả tốt nhất.
    for phai, c in enumerate(s):  #: Đầu phải luôn tiến, mỗi lượt đúng một bước.
        while c in trong:  #: Chữ mới đã có sẵn: phải co lại. Dùng `while` vì có thể phải nhả nhiều chữ mới tới chữ trùng.
            trong.remove(s[trai])  #: Nhả chữ ở đầu trái.
            trai += 1
        trong.add(c)  #: Hết trùng rồi mới cho chữ mới vào.
        tot = max(tot, phai - trai + 1)  #: Độ dài cửa sổ là `phai - trai + 1`. Quên cộng 1 là lỗi hay gặp nhất.
    return tot
