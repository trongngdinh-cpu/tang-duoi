def doi(s, mac_dinh=0):
    try:
        return int(s)
    except (ValueError, TypeError):
        return mac_dinh
