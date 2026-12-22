from types import UnionType
from typing import get_args, get_origin


def khop(x, kieu):
    goc, trong = get_origin(kieu), get_args(kieu)
    if goc is UnionType:
        return any(khop(x, k) for k in trong)
    if goc is list:
        return isinstance(x, list) and all(khop(v, trong[0]) for v in x)
    if goc is dict:
        return isinstance(x, dict) and all(khop(k, trong[0]) and khop(v, trong[1]) for k, v in x.items())
    if kieu is None:
        return x is None
    if kieu is int and isinstance(x, bool):
        return False
    return isinstance(x, kieu)
