def phat(z, da_dung, muc):
    dung = set(da_dung)
    return [(v / muc if v > 0 else v * muc) if i in dung else v for i, v in enumerate(z)]  #: Số dương thì chia, số âm thì nhân, để cả hai trường hợp đều **giảm**. Chia số âm lại làm nó tăng lên.
