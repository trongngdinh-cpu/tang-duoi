def thong_ke(diem: dict[str, float], moc: float | None = None) -> tuple[list[str], float]:  #: Đọc từng mảnh: `diem` là dict từ tên tới số thực. `moc` có thể thiếu nên là `float | None`, mặc định `None`. Trả về một tuple hai phần: list tên và một số thực.
    """Trả về tên những người đạt mốc, và điểm trung bình"""
    dat = [t for t, d in diem.items() if moc is None or d >= moc]  #: Hỏi `moc is None` trước. `or` gặp đúng là dừng nên vế `d >= moc` không bao giờ chạy với `None`.
    return dat, sum(diem.values()) / len(diem)  #: Khớp với kiểu đã hứa: list chữ, rồi số thực.
