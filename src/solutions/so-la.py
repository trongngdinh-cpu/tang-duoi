MIEN_PHI_TU = 300000
PHI_CO_BAN = 20000
PHI_MOI_KG = 5000


def phi_ship(tien, kg):
    if tien >= MIEN_PHI_TU:
        return 0
    return PHI_CO_BAN + kg * PHI_MOI_KG
