"""Đọc trọng số 8 bit: mỗi hàng của ma trận có một hệ số riêng."""
import base64
import json

import numpy as np


def nap(file) -> dict:
    d = json.loads(open(file, encoding="utf-8").read())
    w = {}
    for ten, m in d["w"].items():
        q = np.frombuffer(base64.b64decode(m["b"]), np.int8).reshape(len(m["s"]), -1)
        w[ten] = (q * np.array(m["s"], np.float32)[:, None]).reshape(m["co"]).astype(np.float32)
    return {**{k: d[k] for k in ("bang", "D", "dau", "lop", "T")}, "w": w}
