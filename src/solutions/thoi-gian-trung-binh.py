def trung_binh(trung, nhanh, cham):
    return nhanh + (1 - trung) * cham  #: Lần nào cũng phải hỏi cache trước, nên `nhanh` luôn bị tính. Chỉ những lần trượt mới tốn thêm `cham`.
