MIEN_PHI_TU = 300000  #: Con số có tên thì đọc là hiểu, và cần đổi thì chỉ đổi một chỗ.
PHI_CO_BAN = 20000
PHI_MOI_KG = 5000


def phi_ship(tien, kg):
    if tien >= MIEN_PHI_TU:
        return 0
    return PHI_CO_BAN + kg * PHI_MOI_KG
