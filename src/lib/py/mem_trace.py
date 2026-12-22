"""Chạy code thật từng dòng và chụp lại bộ nhớ sau mỗi dòng: tên, object, các lần gọi hàm.

Dùng sys.settrace của Python nên mọi giá trị đều là giá trị thật, không mô phỏng.
"""
import ast
import dis
import inspect
import io
import json
import sys
import types
from contextlib import redirect_stdout

FILE = "bai.py"
MAX_STEPS, MAX_ITEMS, MAX_TEXT = 220, 12, 46


class TooLong(BaseException):
    pass


def short(text):
    return text if len(text) <= MAX_TEXT else text[: MAX_TEXT - 1] + "…"


class Memory:
    """Đánh số object theo thứ tự xuất hiện. Giữ object lại để id không bị dùng lại."""

    def __init__(self):
        self.ids, self.keep = {}, []

    def number(self, obj):
        if id(obj) not in self.ids:
            self.ids[id(obj)] = len(self.ids) + 1
            self.keep.append(obj)
        return self.ids[id(obj)]

    def ref(self, v, heap):
        if v is None or isinstance(v, (bool, int, float, complex, str, bytes)):
            return {"v": short(repr(v))}
        n = self.number(v)
        if str(n) not in heap:
            heap[str(n)] = None
            heap[str(n)] = self.describe(v, heap)
        return {"r": n}

    def pairs(self, d, heap):
        return [[k if isinstance(k, str) else short(repr(k)), self.ref(v, heap)] for k, v in list(d.items())[:MAX_ITEMS]]

    def describe(self, v, heap):
        if isinstance(v, (list, tuple, set, frozenset)):
            kind = type(v).__name__
            items = list(v)
            if isinstance(v, (set, frozenset)):
                items = sorted(items, key=repr)
            return {"t": kind, "items": [self.ref(x, heap) for x in items[:MAX_ITEMS]], "more": max(0, len(items) - MAX_ITEMS)}
        if isinstance(v, dict):
            return {"t": "dict", "keys": [[short(repr(k)), self.ref(x, heap)] for k, x in list(v.items())[:MAX_ITEMS]], "more": max(0, len(v) - MAX_ITEMS)}
        if isinstance(v, types.FunctionType):
            inner = {}
            for name, cell in zip(v.__code__.co_freevars, v.__closure__ or ()):
                try:
                    inner[name] = cell.cell_contents
                except ValueError:
                    pass
            return {"t": "hàm", "name": v.__name__, "attrs": self.pairs(inner, heap)}
        if isinstance(v, types.MethodType):
            return {"t": "method", "name": v.__func__.__name__, "attrs": [["self", self.ref(v.__self__, heap)]]}
        if isinstance(v, types.GeneratorType):
            f = v.gi_frame
            return {"t": "generator", "name": v.__name__ + (f", dừng ở dòng {f.f_lineno}" if f else ", đã hết"),
                    "attrs": self.pairs({k: x for k, x in f.f_locals.items() if not k.startswith("__")}, heap) if f else []}
        if isinstance(v, type):
            mine = {k: x for k, x in vars(v).items() if not k.startswith("__") or k in ("__init__", "__repr__", "__len__", "__iter__", "__next__", "__enter__", "__exit__", "__call__", "__eq__", "__add__")}
            base = [b.__name__ for b in v.__bases__ if b is not object]
            return {"t": "class", "name": v.__name__ + (f"({', '.join(base)})" if base else ""),
                    "attrs": [[k, {"v": "method"} if callable(x) or isinstance(x, (staticmethod, classmethod, property)) else self.ref(x, heap)] for k, x in list(mine.items())[:MAX_ITEMS]]}
        if type(v).__module__ in ("__main__", "bai") and hasattr(v, "__dict__"):
            return {"t": type(v).__name__, "attrs": self.pairs(vars(v), heap)}
        if isinstance(v, BaseException):
            return {"t": type(v).__name__, "name": short(str(v))}
        return {"t": type(v).__name__, "name": "" if isinstance(v, types.ModuleType) else short(repr(v))}


HIDE = {"__name__", "__builtins__", "__annotations__", "__conditional_annotations__", "__annotate__", "__file__"}


def visible(d):
    out = {}
    for k, v in d.items():
        if k in HIDE or k.startswith("__") or k == ".0" or isinstance(v, types.ModuleType):
            continue
        out[k] = v
    return out


def paused(frame):
    """Generator hoặc coroutine dừng giữa chừng, khác với chạy xong hẳn."""
    if not frame.f_code.co_flags & (inspect.CO_GENERATOR | inspect.CO_COROUTINE):
        return False
    here = [i.opname for i in dis.get_instructions(frame.f_code) if i.offset <= frame.f_lasti]
    return not (here and here[-1].startswith("RETURN"))


def trace(source, asks=()):
    lines = source.split("\n")
    res = {"source": lines, "frames": [], "error": None}
    if len(lines) > 45:
        res["error"] = "Chỉ nhận tối đa 45 dòng."
        return res
    try:
        code = compile(source, FILE, "exec")
    except SyntaxError as e:
        res["error"] = f"Lỗi cú pháp ở dòng {e.lineno}: {e.msg}. Chưa dòng nào được chạy."
        return res

    if any(isinstance(n, ast.Name) and n.id == "input" for n in ast.walk(ast.parse(source))):
        res["error"] = "Minh họa chưa nhận input(). Gán thẳng giá trị, ví dụ ten = \"An\"."
        return res

    mem, out, snaps, active = Memory(), io.StringIO(), [], []
    ns = {"__name__": "__main__"}

    def snap(kind, line, extra=None):
        if len(snaps) >= MAX_STEPS:
            raise TooLong
        heap, calls = {}, []
        for f in active:
            loc = f.f_globals if f.f_code.co_name == "<module>" else f.f_locals
            calls.append({"name": "Chương trình" if f.f_code.co_name == "<module>" else f.f_code.co_name + "()", "line": f.f_lineno,
                          "vars": [[k, mem.ref(v, heap)] for k, v in visible(loc).items()]})
        extra = dict(extra or {})
        if "value" in extra:
            extra["value"] = mem.ref(extra["value"], heap)
        snaps.append({"kind": kind, "line": line, "calls": calls, "heap": heap, "out": out.getvalue(), **extra})

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != FILE or frame.f_code.co_name in ("<listcomp>", "<dictcomp>", "<setcomp>", "<genexpr>", "<lambda>"):
            return None
        if frame.f_code.co_name != "<module>" and not frame.f_code.co_flags & inspect.CO_OPTIMIZED:
            return None  # thân class, không phải hàm
        if event == "call":
            active.append(frame)
            if frame.f_code.co_name != "<module>":
                snap("call", frame.f_lineno, {"fn": frame.f_code.co_name, "again": frame.f_lasti > 0 and frame.f_lineno != frame.f_code.co_firstlineno})
        elif event == "line":
            snap("line", frame.f_lineno)
        elif event == "exception":
            snap("error", frame.f_lineno, {"err": [arg[0].__name__, short(str(arg[1]))]})
        elif event == "return":
            if frame.f_code.co_name != "<module>":
                raised = snaps[-1]["kind"] == "error" and arg is None
                snap("return", frame.f_lineno, {"fn": frame.f_code.co_name, "value": arg, "raised": raised,
                                                "paused": paused(frame)})
            if frame in active:
                active.remove(frame)
        return tracer

    failed = None
    with redirect_stdout(out):
        old = sys.gettrace()
        sys.settrace(tracer)
        try:
            exec(code, ns)
        except TooLong:
            res["error"] = f"Chương trình chạy hơn {MAX_STEPS} bước. Giảm số vòng lặp rồi thử lại."
        except BaseException as e:
            failed = [type(e).__name__, short(str(e))]
        finally:
            sys.settrace(old)
    if res["error"]:
        return res
    heap = {}
    names = [[k, mem.ref(v, heap)] for k, v in visible(ns).items()]
    snaps.append({"kind": "fail" if failed else "end", "line": 0, "calls": [{"name": "Chương trình", "line": 0, "vars": names}], "heap": heap, "out": out.getvalue(), "err": failed})
    res["frames"] = explain(snaps, lines, list(asks))
    return res


def text(ref, heap):
    if "v" in ref:
        return ref["v"]
    o = heap[str(ref["r"])]
    return f"{o['t']} số {ref['r']}"


def owners(n, snap):
    found = []
    for c in snap["calls"]:
        for k, r in c["vars"]:
            if r.get("r") == n and k not in found:
                found.append(k)
    return found


def difference(a, b):
    """Kể lại bằng lời: từ ảnh a sang ảnh b có gì đổi."""
    says = []
    depth = min(len(a["calls"]), len(b["calls"]))
    if depth:
        before, after = dict(a["calls"][depth - 1]["vars"]), dict(b["calls"][depth - 1]["vars"])
        for k, r in after.items():
            if k not in before or before[k] != r:
                if "r" in r and len(owners(r["r"], b)) > 1:
                    says.append(f"{k} trỏ tới {text(r, b['heap'])}, chung với {', '.join(x for x in owners(r['r'], b) if x != k)}.")
                else:
                    says.append(f"{k} {'giờ' if k in before else ''} là {text(r, b['heap'])}.".replace("  ", " "))
        for k in before:
            if k not in after:
                says.append(f"Tên {k} đã bị xóa.")
    for n, o in b["heap"].items():
        if n in a["heap"] and a["heap"][n] != o and o["t"] not in ("generator", "class"):
            who = owners(int(n), b)
            says.append(f"{o['t'][0].upper() + o['t'][1:]} số {n} thay đổi" + (f", nhìn từ {' và '.join(who)} đều thấy." if len(who) > 1 else "."))
    if b["out"] != a["out"]:
        says.append(f"In ra: {b['out'][len(a['out']):].strip()}.")
    return says[:4]


def branch(lines, ran, now):
    """Dòng vừa chạy là điều kiện hay vòng lặp thì nói nó rẽ đường nào."""
    word = lines[ran - 1].split()
    if not word or word[0].rstrip(":") not in ("if", "elif", "while", "for") or not lines[ran - 1].rstrip().endswith(":"):
        return ""
    body = next((k + 1 for k in range(ran, len(lines)) if lines[k].strip() and not lines[k].strip().startswith("#")), 0)
    if word[0] == "for":
        return "" if now == body else "Vòng for đã hết phần tử."
    return f"Điều kiện ở dòng {ran} {'đúng' if now == body else 'sai'}."


def explain(snaps, lines, asks):
    frames = []
    counts = {}
    for i, s in enumerate(snaps):
        prev = snaps[i - 1] if i else None
        ran = prev["line"] if prev else 0
        kind = s["kind"]
        if i == 0:
            says = ["Chưa dòng nào chạy."]
        else:
            says = difference(prev, s)
        turn = branch(lines, ran, s["line"]) if prev and prev["kind"] == "line" and kind in ("line", "end") and len(prev["calls"]) == len(s["calls"]) else ""
        if turn:
            says = [turn] + says
        if kind == "call":
            args = ", ".join(f"{k} = {text(r, s['heap'])}" for k, r in s["calls"][-1]["vars"])
            printed = [x for x in says if x.startswith("In ra")]
            says = printed + ([f"Quay lại hàm {s['fn']}, chạy tiếp từ chỗ đã dừng ở dòng {s['line']}."] if s["again"] else
                              [f"Vào hàm {s['fn']}" + (f" với {args}." if args else ".")])
        elif kind == "return":
            says.append(f"Hàm {s['fn']} thoát ra vì lỗi, không trả về gì." if s["raised"] else
                        f"yield đưa ra {text(s['value'], s['heap'])}, hàm {s['fn']} tạm dừng và nhớ chỗ đang đứng." if s["paused"] else
                        f"Hàm {s['fn']} trả về {text(s['value'], s['heap'])}.")
        elif kind == "error":
            says.append(f"Lỗi {s['err'][0]}: {s['err'][1]}. Python đi tìm except.")
        elif kind == "fail":
            says.append(f"Không ai bắt lỗi {s['err'][0]}, chương trình dừng.")
        elif kind == "end":
            says.append("Hết chương trình.")
        elif not says and prev["kind"] == "call":
            says = ["Chạy tiếp trong hàm." if prev.get("again") else "Bắt đầu chạy thân hàm."]
        elif not says and prev["kind"] == "error":
            says = ["Nhảy thẳng tới chỗ xử lý lỗi."]
        elif not says:
            says = [f"Dòng {ran} chạy xong, không đổi gì trong bộ nhớ."]
        frame = {"kind": kind, "line": s["line"], "ran": ran, "calls": s["calls"], "heap": s["heap"], "out": s["out"],
                 "say": " ".join(says) + (f" Tiếp theo là dòng {s['line']}." if kind == "line" else ""),
                 "value": s.get("value"), "ask": None}
        if kind == "line":
            counts[s["line"]] = counts.get(s["line"], 0) + 1
            for q in asks:
                if q["line"] == s["line"] and q.get("nth", 1) == counts[s["line"]]:
                    frame["ask"] = ask(q, i, snaps)
        frames.append(frame)
    return frames


def ask(q, i, snaps):
    """Đáp án đúng lấy từ chính kết quả chạy, người viết bài chỉ soạn đáp án sai."""
    here, depth = snaps[i], len(snaps[i]["calls"])
    after = next((s for s in snaps[i + 1:] if len(s["calls"]) <= depth and s["kind"] in ("line", "return", "end", "fail", "error")), snaps[-1])
    if q.get("name") == "return":
        right = plain(after["value"], after["heap"]) if after["kind"] == "return" else "Không trả về"
    elif "name" in q:
        r = next((r for c in reversed(after["calls"]) for k, r in c["vars"] if k == q["name"]), None)
        right = plain(r, after["heap"]) if r else "chưa có"
    elif q.get("next"):
        right = f"Dòng {after['line']}" if after["line"] else "Hết chương trình"
    else:
        right = after["out"][len(here["out"]):].strip().replace("\n", ", ") or ("Báo lỗi" if after["kind"] in ("fail", "error") else "Không in gì")
    options = [right] + [w for w in q["wrong"] if w != right]
    k = i % len(options)
    options = options[k:] + options[:k]
    text_q = q.get("q") or ("Dòng này in ra gì?" if "name" not in q else "Hàm trả về gì?" if q["name"] == "return" else f"Sau dòng này, {q['name']} là gì?")
    return {"q": text_q, "options": [{"label": o, "ok": o == right, "hint": "" if o == right else q.get("hint", "Chưa đúng. Nhìn lại bảng tên và các mũi tên.")} for o in options]}


def plain(r, heap, depth=0):
    if "v" in r:
        return r["v"]
    o = heap[str(r["r"])]
    if depth > 3:
        return "…"
    if "items" in o:
        inside = ", ".join(plain(x, heap, depth + 1) for x in o["items"])
        return {"list": f"[{inside}]", "tuple": f"({inside}{',' if len(o['items']) == 1 else ''})"}.get(o["t"], "{" + inside + "}" if inside else "set()")
    if "keys" in o:
        return "{" + ", ".join(f"{k}: {plain(x, heap, depth + 1)}" for k, x in o["keys"]) + "}"
    return o["t"]


def mem_json(source, asks_json="[]"):
    return json.dumps(trace(source, json.loads(asks_json)), ensure_ascii=False)
