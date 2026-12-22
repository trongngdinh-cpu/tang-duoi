def gom(ds: list[tuple[str, str]]) -> dict[str, list[str]]:
    ra: dict[str, list[str]] = {}
    for nhom, ten in ds:
        ra.setdefault(nhom, []).append(ten)
    return ra
