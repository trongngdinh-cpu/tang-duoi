def on_dinh(kq, tien):
    n, dung = len(kq), sum(sum(k) for k in kq.values())
    return {"trung_binh": round(sum(sum(k) / len(k) for k in kq.values()) / n, 3),
            "it_nhat_mot": round(sum(any(k) for k in kq.values()) / n, 3),
            "tat_ca": round(sum(all(k) for k in kq.values()) / n, 3),
            "that_thuong": sorted(v for v, k in kq.items() if any(k) and not all(k)),
            "tien_moi_lan_xong": round(tien / dung, 3) if dung else None}
