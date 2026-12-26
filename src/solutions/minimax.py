def minimax(the, toi_max, nuoc, diem):
    tiep = nuoc(the)
    if not tiep:  #: Hết ván. Chỉ ở đây mới có điểm thật.
        return diem(the)
    ds = [minimax(t, not toi_max, nuoc, diem) for t in tiep]  #: Điểm của từng nhánh, tính với lượt của **người kia**. Quên `not` thì máy tưởng đối thủ đang giúp mình.
    return max(ds) if toi_max else min(ds)  #: Không cần số khởi đầu, nên điểm toàn số âm vẫn đúng.
