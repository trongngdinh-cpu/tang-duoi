def trang(ds, tu=0, moi_trang=5):
    if not ds:
        return "(không có kết quả)"
    if not 0 <= tu < len(ds):
        return f"lỗi: tu phải từ 0 tới {len(ds) - 1}"
    den = min(tu + moi_trang, len(ds))
    duoi = "hết" if den == len(ds) else f"gọi lại với tu={den} để xem tiếp"
    return "\n".join([f"{i}. {x}" for i, x in enumerate(ds[tu:den], tu + 1)] + [f"[{tu + 1}-{den} trong {len(ds)}, {duoi}]"])
