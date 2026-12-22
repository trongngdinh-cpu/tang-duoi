def thong_ke(diem: dict[str, float], moc: float | None = None) -> tuple[list[str], float]:
    """Trả về tên những người đạt mốc, và điểm trung bình"""
    dat = [t for t, d in diem.items() if moc is None or d >= moc]
    return dat, sum(diem.values()) / len(diem)
