def boc(doi, theo_doi, ngan_sach):
    nhat_ky = []

    class Boc:
        def __init__(self, that, goc):
            object.__setattr__(self, "_that", that)
            object.__setattr__(self, "_goc", goc)
            if not goc:
                object.__setattr__(self, "nhat_ky", nhat_ky)

        def __getattr__(self, ten):
            gia_tri, duong = getattr(self._that, ten), f"{self._goc}.{ten}" if self._goc else ten  #: Đứng giữa: ai hỏi thuộc tính nào thì lấy của đối tượng thật.
            if duong in theo_doi:
                def goi(*a, **k):
                    if len(nhat_ky) >= ngan_sach:  #: Kiểm **trước** khi gọi, quá ngân sách thì dừng ngay.
                        raise RuntimeError(f"đã gọi đủ {ngan_sach} lần, dừng ở {duong}")
                    nhat_ky.append((duong, k))
                    return gia_tri(*a, **k)
                return goi
            if any(t.startswith(duong + ".") for t in theo_doi):
                return Boc(gia_tri, duong)  #: Đi sâu hơn, vì hàm cần đếm có thể nằm ở `client.messages.create`.
            return gia_tri

        def __setattr__(self, ten, gia_tri):
            setattr(self._that, ten, gia_tri)

    return Boc(doi, "")
