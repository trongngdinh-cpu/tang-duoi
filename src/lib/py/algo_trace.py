"""Chạy một thuật toán thật rồi ghi lại từng bước cho phần vẽ. Người viết bài chỉ viết code Python và chú thích:

    #= tên bước bằng lời          hiện ở cột Các bước, kể cả khi bản Python còn khóa
    #: lời kể {biểu thức}         một bước của minh họa, tính sau khi dòng đó chạy xong. Dòng if, while, for viết
                                  "chung || khi đúng || khi sai"
    #? câu hỏi | đúng | sai       hỏi trước khi chạy dòng này. Với dòng if, while viết #?? câu hỏi | nếu đúng | nếu sai
    #+ tên bộ đếm {số}            cộng vào bộ đếm mỗi lần dòng này chạy

Giá trị nào cũng lấy từ lần chạy thật bằng sys.settrace, không mô phỏng.
"""
import ast
import json
import math
import re
import sys

FILE = "thuat_toan.py"
MAX_FRAMES, MAX_LINES = 420, 400_000
MARK = re.compile(r"\s*#(=|:|\?\?|\?|\+)\s")


def holes(text):
    """Cắt lời kể thành chữ thường và biểu thức trong ngoặc nhọn, ngoặc lồng nhau cũng được"""
    out, start, deep, at = [], 0, 0, 0
    for i, c in enumerate(text):
        if c == "{":
            if deep == 0:
                out.append((False, text[start:i]))
                at = i + 1
            deep += 1
        elif c == "}" and deep:
            deep -= 1
            if deep == 0:
                out.append((True, text[at:i]))
                start = i + 1
    out.append((False, text[start:]))
    return out


class TooLong(BaseException):
    pass


class Old:
    """Giá trị trước khi dòng chạy, dùng trong lời kể: {truoc.lo}"""

    def __init__(self, d):
        self.__dict__.update(d)


def show(v, spec=""):
    if spec:
        return format(v, spec)
    if hasattr(v, "tolist"):
        v = v.tolist()
    if isinstance(v, float):
        if math.isinf(v):
            return "∞" if v > 0 else "-∞"
        t = f"{v:.4g}"
        return t if "e" not in t else f"{v:.2e}"
    if isinstance(v, (list, tuple)):
        inside = ", ".join(quoted(x) for x in v)
        return f"[{inside}]" if isinstance(v, list) else f"({inside}{',' if len(v) == 1 else ''})"
    if isinstance(v, (set, frozenset)):
        return "{" + ", ".join(quoted(x) for x in sorted(v, key=repr)) + "}" if v else "{}"
    if isinstance(v, dict):
        return "{" + ", ".join(f"{quoted(k)}: {quoted(x)}" for k, x in v.items()) + "}"
    if v is not None and not isinstance(v, (str, int, bool, bytes)) and hasattr(v, "__dict__"):
        return label_of(v)
    return str(v)


def quoted(v):
    return repr(v) if isinstance(v, str) else show(v)


def label_of(o):
    for k in ("val", "ten", "key", "nhan", "data"):
        if hasattr(o, k):
            return show(getattr(o, k))
    return type(o).__name__


def fill(template, env):
    def one(expr):
        spec = ""
        k = re.search(r":([.,+\d]*[dfeg%]?|[.,\d]+)$", expr)
        if k and k.group(1) and expr.count("[") == expr.count("]") and "[" not in expr[k.start():]:
            try:
                compile(expr[:k.start()], "", "eval")
                expr, spec = expr[:k.start()], k.group(1)
            except SyntaxError:
                pass
        return show(eval(expr, env), spec)
    return "".join(one(t) if code else t for code, t in holes(template))


def parse(source):
    """Tách chú thích ra khỏi code. Trả về code sạch và chú thích theo từng dòng."""
    clean, notes = [], {}
    for n, line in enumerate(source.split("\n"), 1):
        parts = MARK.split(line)
        clean.append(parts[0].rstrip())
        note = {}
        for mark, text in zip(parts[1::2], parts[2::2]):
            text = text.strip()
            if mark == "=":
                note["step"] = text
            elif mark == ":":
                note["say"] = [x.strip() for x in text.split("||")]
            elif mark == "+":
                cut = holes(text)
                note.setdefault("count", []).append(("".join(t for code, t in cut if not code).strip(), next((t for code, t in cut if code), None)))
            else:
                q = [x.strip() for x in text.split(" | ")]
                note["ask"] = {"q": q[0], "options": q[1:], "branch": mark == "??"}
        if note:
            notes[n] = note
    return clean, notes


def bodies(tree):
    out = {}
    for n in ast.walk(tree):
        if isinstance(n, (ast.If, ast.While, ast.For)):
            out[n.lineno] = (n.body[0].lineno, max(x.end_lineno for x in n.body))
    return out


def num(v):
    """Giá trị đơn giản để phần vẽ dùng: số giữ là số, còn lại thành chữ"""
    if isinstance(v, bool) or v is None:
        return str(v)
    if isinstance(v, int):
        return v
    if hasattr(v, "item") and not hasattr(v, "__len__"):
        v = v.item()
    if isinstance(v, float):
        return show(v) if math.isinf(v) or math.isnan(v) else float(f"{v:.5g}")
    return v if isinstance(v, str) else show(v)


def seq(v):
    if hasattr(v, "tolist"):
        v = v.tolist()
    return list(v)


class Views:
    def __init__(self, specs):
        self.specs = specs
        self.ids, self.keep = {}, []
        self.seen = [[] for _ in specs]
        self.last = [None] * len(specs)

    def id(self, o):
        if id(o) not in self.ids:
            self.ids[id(o)] = len(self.ids) + 1
            self.keep.append(o)
        return self.ids[id(o)]

    def build(self, env, calls):
        out = []
        for i, s in enumerate(self.specs):
            try:
                v = self.one(i, s, env, calls)
            except (NameError, AttributeError, KeyError, IndexError, UnboundLocalError):
                v = {"an": True} if "an" in s["opt"] else self.last[i]
            out.append(None if v == self.last[i] else v)
            self.last[i] = v
        return out

    def one(self, i, s, env, calls):
        kind, opt = s["kind"], s["opt"]

        def get(name, default=None):
            if name not in opt:
                return default
            try:
                return eval(opt[name], env)
            except (NameError, AttributeError, KeyError, IndexError, TypeError):
                return default

        def names(key):
            res = []
            for n in (x.strip() for x in opt.get(key, "").split(",") if x.strip()):
                try:
                    res.append((n, eval(n, env)))
                except (NameError, AttributeError, KeyError, IndexError, TypeError):
                    pass
            return res

        def many(key):
            v = get(key)
            if v is None:
                return []
            return [num(x) for x in v] if isinstance(v, (list, tuple, set, frozenset, range, dict)) or hasattr(v, "tolist") else [num(v)]

        if kind == "goi":
            return {"calls": [c["label"] for c in calls["stack"]]}
        if kind == "caygoi":
            return {"nodes": [dict(c) for c in calls["tree"]][:120]}
        v = eval(s["expr"], env)
        if kind in ("day", "cot"):
            a = seq(v)[:40]
            on = get("vung")
            return {"a": [num(x) for x in a], "p": [[n, x] for n, x in names("tro") if isinstance(x, int) and -1 <= x <= len(a)], "hot": many("sang"),
                    "on": [int(on[0]), int(on[1])] if on else None, "done": many("xong"), "off": many("bo")}
        if kind in ("chong", "hang"):
            return {"a": [num(x) for x in seq(v)][:40 if kind == "hang" else 24], "hot": many("sang"), "chon": "sang" in opt}
        if kind == "tu":
            items = list(v.items()) if isinstance(v, dict) else list(enumerate(v))
            return {"kv": [[num(k), [num(y) for y in x][:8] if isinstance(x, list) else num(x)] for k, x in items[:24]], "hot": many("sang"), "more": max(0, len(items) - 24)}
        if kind in ("bang", "nhiet"):
            m = [seq(r) for r in seq(v)]
            o = get("o")
            return {"m": [[num(x) for x in r][:20] for r in m[:20]], "o": [int(x) for x in o] if o else None, "from": [[int(y) for y in x] for x in (get("tu") or [])],
                    "rows": [show(x) for x in get("hang", [])], "cols": [show(x) for x in get("cot", [])], "done": [[int(y) for y in x] for x in (get("xong") or [])]}
        if kind == "dt":
            nodes, edges, both = [], [], opt.get("huong", "co") != "co"
            pairs = v.items() if isinstance(v, dict) else enumerate(v)
            for u, nb in pairs:
                if num(u) not in nodes:
                    nodes.append(num(u))
                for x in (nb.items() if isinstance(nb, dict) else nb):
                    t, w = x if isinstance(x, tuple) else (x, None)
                    if num(t) not in nodes:
                        nodes.append(num(t))
                    if not (both and any(e[0] == num(t) and e[1] == num(u) for e in edges)):
                        edges.append([num(u), num(t), None if w is None else num(w)])
            lab = get("nhan") or {}
            pos = get("vt")
            e = get("canh")
            return {"n": nodes, "e": edges, "dir": not both, "cur": many("dang"), "done": many("da"), "wait": many("cho"),
                    "lab": [[num(k), num(x)] for k, x in (lab.items() if isinstance(lab, dict) else enumerate(lab))], "ce": [num(x) for x in e][:2] if e else None,
                    "tree": [[num(a), num(b)] for a, b in (get("cay") or [])], "pos": [[num(k), list(p)] for k, p in pos.items()] if pos else None}
        if kind == "vun":
            a = [num(x) for x in seq(v)][:31]
            return {"n": [[k, a[k], [c for c in (2 * k + 1, 2 * k + 2) if c < len(a)], ""] for k in range(len(a))], "root": 0 if a else None, "bin": True, "p": [], "hot": many("sang"), "done": many("xong")}
        if kind == "cay":
            nodes = []

            def kids(o):
                if isinstance(o, dict):
                    return [(c, str(k)) for k, c in o.items() if isinstance(c, dict)], False
                if hasattr(o, "left") or hasattr(o, "right"):
                    return [(getattr(o, "left", None), ""), (getattr(o, "right", None), "")], True
                c = getattr(o, "con", None) or getattr(o, "children", None) or []
                return ([(x, str(k)) for k, x in c.items()] if isinstance(c, dict) else [(x, "") for x in c]), False

            def walk(o, edge, depth):
                k, two = kids(o)
                mine = [self.id(o), "" if isinstance(o, dict) else label_of(o) if not hasattr(o, "het") else ("•" if o.het else ""), None, edge]
                nodes.append(mine)
                mine[2] = [None if c is None else walk(c, e, depth + 1) for c, e in k] if two else [walk(c, e, depth + 1) for c, e in k if c is not None]
                return mine[0]

            if v is None:
                return {"n": [], "root": None, "bin": True, "p": [], "hot": [], "done": []}
            two = kids(v)[1]
            root = walk(v, "", 0)
            alive = {n[0] for n in nodes}

            def refs(key):
                x = get(key)
                xs = x if isinstance(x, (list, tuple, set)) else [x]
                return [self.id(o) for o in xs if o is not None and id(o) in self.ids and self.ids[id(o)] in alive]
            return {"n": nodes, "root": root, "bin": two, "p": [[n, self.id(o)] for n, o in names("tro") if o is not None and id(o) in self.ids], "hot": refs("sang"), "done": refs("xong")}
        if kind == "lk":
            seen = self.seen[i]
            tro = names("tro")
            for o in [v] + [o for _, o in tro]:
                k = 0
                while o is not None and hasattr(o, "next") and k < 40:
                    if not any(o is x for x in seen):
                        seen.append(o)
                    o, k = o.next, k + 1
            at = {id(o): k for k, o in enumerate(seen)}
            return {"n": [[label_of(o), at.get(id(o.next)) if o.next is not None else None] for o in seen], "p": [[n, at.get(id(o))] for n, o in tro]}
        if kind == "duong":
            return {"s": [[k, [num(x) for x in seq(xs)]] for k, xs in v.items()], "x": [num(x) for x in get("x", [])]}
        if kind == "diem":
            pts = [[num(y) for y in p] for p in seq(v)]
            return {"pts": pts[:200], "lines": [[num(y) for y in x] for x in (get("thang") or [])], "seg": [[num(y) for y in x] for x in (get("doan") or [])], "c": [[num(y) for y in x] for x in (get("tam") or [])],
                    "hot": many("sang"), "box": get("khung")}
        if kind == "mui":
            m = get("luoi")
            return {"v": [[num(y) for y in x] for x in seq(v)], "m": [[num(y) for y in seq(r)] for r in seq(m)] if m is not None else None, "r": num(get("khung", 5)), "pts": [[num(y) for y in p] for p in (get("diem") or [])],
                    "seg": [[num(y) for y in p] for p in (get("doan") or [])], "hot": many("sang")}
        if kind == "dai":
            return {"iv": [[num(y) for y in x] for x in seq(v)], "hot": many("sang"), "done": many("xong"), "res": [[num(y) for y in x] for x in (get("kq") or [])]}
        if kind == "thu":
            return {"m": [[str(x.get("role", "")), show(x.get("content", ""))[:600]] for x in v]}
        if kind == "chu":
            return {"t": show(v)[:1200]}
        raise ValueError(f"không có kiểu vẽ {kind}")


def literal(text, default):
    """Đọc dữ liệu người học gõ vào, theo kiểu của dữ liệu mẫu"""
    t = text.strip()
    if isinstance(default, str):
        return text.strip()
    try:
        if isinstance(default, list) and not t.startswith("["):
            return [ast.literal_eval(x.strip()) if re.fullmatch(r"-?(\d+\.?\d*|\.\d+)", x.strip()) else x.strip() for x in re.split(r"[,;]" if re.search("[,;]", t) else r"\s+", t) if x.strip()]
        v = ast.literal_eval(t)
    except (ValueError, SyntaxError):
        raise ValueError("Chưa đọc được dữ liệu này. Dãy số thì gõ các số cách nhau bằng dấu phẩy.") from None
    if isinstance(default, (int, float)) and not isinstance(v, (int, float)):
        raise ValueError("Chỗ này cần một con số.")
    if type(default) in (list, dict, tuple) and type(v) is not type(default):
        raise ValueError(f"Chỗ này cần dạng giống mẫu: {default!r}")
    return v


def run(spec, values, frames_on=True):
    """spec: {source, call, views, vars, check}. values: {tên: giá trị}"""
    clean, notes = parse(spec["source"])
    text = "\n".join(clean)
    tree = ast.parse(text)
    code, body = compile(text, FILE, "exec"), bodies(tree)
    steps = [[n, (len(clean[n - 1]) - len(clean[n - 1].lstrip())) // 4, notes[n]["step"]] for n in sorted(notes) if "step" in notes[n]]
    res = {"code": clean, "steps": steps, "frames": [], "counts": {c[0]: 0 for n in sorted(notes) for c in notes[n].get("count", [])}, "error": None, "value": None}
    counts, frames = res["counts"], res["frames"]
    views = Views(spec.get("views", []))
    calls = {"stack": [], "tree": []}
    pending, asked, budget = {}, {}, [MAX_LINES]
    ns = {"__name__": "thuat_toan", "INF": math.inf, "math": math, "show": show}
    label = spec.get("label")

    def env_of(frame, extra=None):
        env = dict(ns)
        for f in stack:
            env.update({k: v for k, v in f.f_locals.items()})
        env.update(frame.f_locals)
        env.update(extra or {})
        env["dem"] = counts
        return env

    def finish(frame, nxt=None, value=None, leaving=False):
        """Dòng trước đó của frame này vừa chạy xong"""
        if frame not in pending:
            return
        line, before = pending.pop(frame)
        note = notes.get(line)
        if not note:
            return
        turn = None
        if line in body:
            turn = nxt is not None and body[line][0] <= nxt <= body[line][1]
        env = None
        for name, expr in note.get("count", []):
            if clean[line - 1].lstrip().startswith("for ") and turn is False:
                continue
            counts[name] += 1 if expr is None else int(eval(expr, env_of(frame, {"truoc": Old(before)})))
        if frames_on and "say" in note:
            env = env_of(frame, {"truoc": Old(before), "tra_ve": value})
            say = note["say"]
            t = say[0] if turn is None or len(say) == 1 else " ".join(x for x in (say[0], say[1] if turn else say[2] if len(say) > 2 else "") if x)
            if len(say) == 3 and turn is False and clean[line - 1].lstrip().startswith("for "):
                t = say[2]
            if t:
                add(line, fill(t, env), env, note.get("ask"), turn)

    def add(line, say, env, ask=None, turn=None):
        if len(frames) >= MAX_FRAMES:
            raise TooLong
        f = {"line": line, "say": say, "views": views.build(env, calls), "counts": dict(counts)}
        vs = []
        for v in spec.get("vars", []):
            try:
                vs.append([v, show(eval(v, env))])
            except Exception:
                vs.append([v, "-"])
        f["vars"] = vs
        if ask and frames and asked.get(line, 0) < 3 and sum(asked.values()) < 6 and "ask" not in frames[-1]:
            q = question(ask, env, turn, len(frames))
            if q:
                asked[line] = asked.get(line, 0) + 1
                frames[-1]["ask"] = q
        frames.append(f)

    stack = []

    def tracer(frame, event, arg):
        if frame.f_code.co_filename != FILE:
            return None
        name = frame.f_code.co_name
        if name.startswith("<") or name not in funcs:
            return None
        budget[0] -= 1
        if budget[0] < 0:
            raise TooLong
        if event == "call":
            if frame in stack:
                return tracer
            stack.append(frame)
            if frames_on and (label or any(v["kind"] in ("goi", "caygoi") for v in spec.get("views", []))):
                only = spec.get("only")
                if not only or name == only:
                    t = fill(label, env_of(frame)) if label else name
                    calls["tree"].append({"i": len(calls["tree"]), "p": calls["stack"][-1]["i"] if calls["stack"] else None, "l": t, "r": None, "s": "on"})
                    calls["stack"].append({"i": len(calls["tree"]) - 1, "label": t, "f": frame})
            note = notes.get(frame.f_code.co_firstlineno)
            if note and "say" in note and frames_on:
                add(frame.f_code.co_firstlineno, fill(note["say"][0], env_of(frame)), env_of(frame), note.get("ask"))
            for cname, expr in (note or {}).get("count", []):
                counts[cname] += 1 if expr is None else int(eval(expr, env_of(frame)))
        elif event == "line":
            if frame in pending and pending[frame][0] == frame.f_lineno and frame.f_lineno not in body:
                return tracer  # comprehension chạy ngay trong dòng nên Python báo dòng đó nhiều lần
            finish(frame, frame.f_lineno)
            if frame.f_lineno in notes:
                pending[frame] = (frame.f_lineno, dict(frame.f_locals))
        elif event == "return":
            if frame.f_code.co_flags & 0x20 and "RETURN" not in last_op(frame):
                return tracer
            if calls["stack"] and calls["stack"][-1]["f"] is frame:
                t = calls["tree"][calls["stack"][-1]["i"]]
                t["r"], t["s"] = (show(arg)[:18] if arg is not None else None), "done"
            finish(frame, None, arg, True)
            if calls["stack"] and calls["stack"][-1]["f"] is frame:
                calls["stack"].pop()
            if frame in stack:
                stack.remove(frame)
        return tracer

    funcs = {n.name for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith("_")}
    old = sys.gettrace()
    limit = sys.getrecursionlimit()
    try:
        exec(code, ns)
        ns.update(values)
        for cond, msg in spec.get("check", []) if frames_on else []:
            if not eval(cond, ns):
                res["error"] = msg
                return res
        call = compile(spec["call"], "goi", "eval")
        sys.settrace(tracer)
        try:
            res["value"] = show(eval(call, ns))[:300]
        finally:
            sys.settrace(old)
    except TooLong:
        res["error"] = f"Dữ liệu này cần hơn {MAX_FRAMES} bước. Thử dữ liệu ngắn hơn."
    except BaseException as e:
        res["error"] = f"{type(e).__name__}: {e}"
    finally:
        sys.settrace(old)
        sys.setrecursionlimit(limit)
    return res


def last_op(frame):
    import dis
    here = [i.opname for i in dis.get_instructions(frame.f_code) if i.offset <= frame.f_lasti]
    return here[-1] if here else ""


def question(ask, env, turn, k):
    try:
        opts = [fill(o, env) for o in ask["options"]]
        q = fill(ask["q"], env)
    except Exception:
        return None
    right = opts[0] if not ask["branch"] or turn else opts[1]
    rest = []
    for o in opts:
        if o != right and o not in rest:
            rest.append(o)
    if not rest:
        return None
    all_ = sorted([right] + rest) if ask["branch"] else [right] + rest
    if not ask["branch"]:
        k %= len(all_)
        all_ = all_[k:] + all_[:k]
    return {"q": q, "options": [{"label": o, "ok": o == right} for o in all_]}


def measure(spec, setup, ns):
    """Đếm số phép toán thật theo n, không ghi bước"""
    out = []
    for n in ns:
        env = {"n": n}
        exec(setup, env)
        r = run(spec, {k: v for k, v in env.items() if k in spec["inputs"]}, False)
        if r["error"]:
            break
        out.append([n, sum(r["counts"].values())])
    return out


def algo_json(spec_json, texts_json):
    """Chạy với dữ liệu người học gõ vào"""
    spec, texts = json.loads(spec_json), json.loads(texts_json)
    try:
        values = {k: literal(texts[k], ast.literal_eval(d)) for k, d in spec["inputs"].items()}
    except ValueError as e:
        return json.dumps({"error": str(e), "frames": []}, ensure_ascii=False)
    return json.dumps(run(spec, values), ensure_ascii=False)


def build_json(spec_json):
    """Lúc dựng web: chạy sẵn mọi dữ liệu mẫu và đo số phép toán"""
    spec = json.loads(spec_json)
    base = {k: ast.literal_eval(v) for k, v in spec["inputs"].items()}
    runs = []
    for p in spec["presets"]:
        r = run(spec, {**base, **{k: ast.literal_eval(v) for k, v in p["set"].items()}})
        if r["error"]:
            raise ValueError(f"{p['name']}: {r['error']}")
        runs.append(r)
    code = runs[0]["code"]
    out = {"code": code, "skip": code.index("#%%") + 1 if "#%%" in code else 0, "steps": runs[0]["steps"], "runs": [{"frames": r["frames"], "value": r["value"]} for r in runs]}
    out["growth"] = measure(spec, spec["measure"]["setup"], spec["measure"]["ns"]) if spec.get("measure") else None
    return json.dumps(out, ensure_ascii=False)
