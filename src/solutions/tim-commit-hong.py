def tim_hong(n, tot):
    con_tot, da_hong = 0, n - 1  #: Luôn giữ một commit chắc chắn tốt và một commit chắc chắn hỏng.
    while da_hong - con_tot > 1:  #: Khi hai đầu đứng sát nhau thì commit hỏng đầu tiên chính là đầu bên phải.
        giua = (con_tot + da_hong) // 2
        if tot(giua):  #: Mỗi lần thử bỏ được một nửa. 1 000 commit chỉ cần thử khoảng 10 lần, đó là cách `git bisect` làm việc.
            con_tot = giua
        else:
            da_hong = giua
    return da_hong
