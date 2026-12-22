def tim_hong(n, tot):
    con_tot, da_hong = 0, n - 1
    while da_hong - con_tot > 1:
        giua = (con_tot + da_hong) // 2
        if tot(giua):
            con_tot = giua
        else:
            da_hong = giua
    return da_hong
