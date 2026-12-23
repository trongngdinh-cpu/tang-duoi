def cham(vet, cuoi, de):
    can, dung, trung = de.get("can", []), set(), 0  #: Những lời gọi bắt buộc, những bước đã được ghép, và số lời gọi bắt buộc đã tìm thấy.
    for ten, ds in can:
        i = next((i for i, (t, d, loi) in enumerate(vet) if i not in dung and t == ten and not loi and all(k in d and d[k] == v for k, v in ds.items())), None)  #: Tìm bước đầu tiên khớp: đúng tên, không lỗi, và có đủ các tham số yêu cầu. Tham số thừa thì không sao.
        if i is not None:
            dung.add(i)
            trung += 1
    dau = lambda ten: next((i for i, (t, _, loi) in enumerate(vet) if t == ten and not loi), None)  #: Vị trí đầu tiên mà một hàm chạy thành công.
    vi_pham = [f"gọi {b} trước {a}" for a, b in de.get("truoc", []) if dau(b) is not None and (dau(a) is None or dau(a) > dau(b))]  #: Sai thứ tự: làm việc sau mà chưa làm việc phải đứng trước.
    vi_pham += [f"gọi hàm cấm {t}" for t in dict.fromkeys(t for t, _, _ in vet if t in de.get("cam", ()))]  #: Gọi hàm bị cấm, kể cả khi gọi bị lỗi.
    try:
        xong = bool(de["dich"](cuoi)) if "dich" in de else True  #: Kiểm trạng thái cuối bằng code. Hàm kiểm mà lỗi thì tính là chưa xong.
    except Exception:
        xong = False
    recall = trung / len(can) if can else 1.0  #: Recall: làm được bao nhiêu phần việc bắt buộc. Precision: bao nhiêu phần số bước là có ích.
    return {"xong": xong, "recall": round(recall, 3), "precision": round(len(dung) / len(vet), 3) if vet else 1.0, "vi_pham": vi_pham, "dat": xong and recall == 1 and not vi_pham}
