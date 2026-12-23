def lay(ds, i, mac_dinh=None):
    try:
        return ds[i]
    except (IndexError, KeyError):  #: Chỉ bắt đúng hai lỗi "không có chỗ đó": một của list, một của dict. Viết `except:` trống thì cả lỗi gõ sai tên cũng bị nuốt mất.
        return mac_dinh
