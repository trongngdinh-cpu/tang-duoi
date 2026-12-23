def cham(vet, cuoi, de):
    can, dung, trung = de.get("can", []), set(), 0
    for ten, ds in can:
        i = next((i for i, (t, d, loi) in enumerate(vet) if i not in dung and t == ten and not loi and all(k in d and d[k] == v for k, v in ds.items())), None)
        if i is not None:
            dung.add(i)
            trung += 1
    dau = lambda ten: next((i for i, (t, _, loi) in enumerate(vet) if t == ten and not loi), None)
    vi_pham = [f"gọi {b} trước {a}" for a, b in de.get("truoc", []) if dau(b) is not None and (dau(a) is None or dau(a) > dau(b))]
    vi_pham += [f"gọi hàm cấm {t}" for t in dict.fromkeys(t for t, _, _ in vet if t in de.get("cam", ()))]
    try:
        xong = bool(de["dich"](cuoi)) if "dich" in de else True
    except Exception:
        xong = False
    recall = trung / len(can) if can else 1.0
    return {"xong": xong, "recall": round(recall, 3), "precision": round(len(dung) / len(vet), 3) if vet else 1.0, "vi_pham": vi_pham, "dat": xong and recall == 1 and not vi_pham}
