"""Chạy từng lệnh bytecode của một chương trình nhỏ và ghi lại mọi bước.

Bytecode lấy từ chính compiler của CPython (module dis), không tự chế.
Kết quả là danh sách bước (frames) để phần vẽ đọc.
"""
import builtins
import dis
import io
import json
import operator
import sys
from contextlib import redirect_stdout

NULL = object()
OPS = {
    "+": operator.add, "-": operator.sub, "*": operator.mul,
    "//": operator.floordiv, "%": operator.mod, "/": operator.truediv,
}
BUILTINS = {"print": print, "int": int, "str": str, "len": len, "abs": abs}
MAX_LINES, MAX_OPS, MAX_LEN = 12, 80, 60


def show(value):
    if value is NULL:
        return "trống"
    for name, fn in BUILTINS.items():
        if value is fn:
            return name
    text = repr(value)
    return text if len(text) <= MAX_LEN else text[: MAX_LEN - 1] + "…"


def instructions(code):
    out = []
    for ins in dis.get_instructions(code):
        if ins.opname in ("CACHE", "NOP", "EXTENDED_ARG", "NOT_TAKEN"):
            continue
        line = ins.positions.lineno if ins.positions else None
        arg = "" if ins.arg is None or ins.opname == "RESUME" else (ins.argrepr or str(ins.arg))
        out.append({"op": ins.opname, "arg": arg, "line": line or 0, "val": ins.argval})
    # Hai lệnh cuối trả None về cho nơi gọi, không ứng với dòng nào người học viết.
    if len(out) >= 2 and out[-1]["op"] == "RETURN_VALUE":
        out[-1]["line"] = out[-2]["line"] = 0
    return out


def repeat_size(a, b):
    """Độ dài nếu đem lặp string. Dùng để chặn trước khi tạo ra chuỗi khổng lồ."""
    if isinstance(a, str) and isinstance(b, int):
        return len(a) * b
    if isinstance(b, str) and isinstance(a, int):
        return len(b) * a
    return 0


def question(a, b, sign, index):
    """Câu đoán trước BINARY_OP: ba lựa chọn, đúng một đáp án."""
    def attempt(s):
        if s == "*" and repeat_size(a, b) > 2000:
            return "Báo lỗi"
        try:
            return show(OPS[s](a, b))
        except Exception:
            return "Báo lỗi"

    right = attempt(sign)
    pool = [attempt(s) for s in ("+", "*", "-") if s != sign] + [show(b), show(a), "Báo lỗi"]
    wrong = []
    for item in pool:
        if item != right and item not in wrong:
            wrong.append(item)
    options = [right] + wrong[:2]
    k = index % len(options)
    options = options[k:] + options[:k]
    return {
        "q": f"{show(a)} {sign} {show(b)} ra gì?",
        "options": [
            {"label": o, "ok": o == right,
             "hint": "" if o == right else f"Chưa đúng. Nhìn kỹ kiểu của {show(a)} và {show(b)}, rồi áp dụng phép {sign}."}
            for o in options
        ],
    }


def trace(source):
    result = {"version": ".".join(map(str, sys.version_info[:3])), "source": source.split("\n"),
              "ops": [], "frames": [], "error": None}
    if len(result["source"]) > MAX_LINES:
        result["error"] = f"Chỉ nhận tối đa {MAX_LINES} dòng."
        return result
    try:
        code = compile(source, "bai.py", "exec")
    except SyntaxError as e:
        result["error"] = f"Compiler dừng ở dòng {e.lineno}: {e.msg}. Chưa có lệnh nào được chạy."
        return result

    ops = instructions(code)
    if len(ops) > MAX_OPS:
        result["error"] = "Chương trình hơi dài. Thử vài dòng ngắn hơn."
        return result
    result["ops"] = [{k: o[k] for k in ("op", "arg", "line")} for o in ops]

    frames, stack, names, out = [], [], {}, io.StringIO()
    state = {"shown": 0, "ran": 0}

    def add(phase, say, pc=-1, line=0, changed="", ask=None, error=False):
        frames.append({
            "phase": phase, "say": say, "pc": pc, "line": line, "shown": state["shown"], "ran": state["ran"],
            "stack": [show(v) for v in stack], "names": [[k, show(v)] for k, v in names.items()],
            "changed": changed, "out": out.getvalue(), "ask": ask, "error": error,
        })

    count = len([s for s in result["source"] if s.strip()])
    add("doc", f"Interpreter mở file và đọc {count} dòng. Lúc này đây mới chỉ là chữ." if count
        else "File rỗng, nhưng interpreter vẫn mở và đọc nó.")

    at = 0
    while at < len(ops):
        end = at
        while end < len(ops) and ops[end]["line"] == ops[at]["line"]:
            end += 1
        line, n = ops[at]["line"], end - at
        state["shown"] = end
        if line and ops[at]["op"] != "RESUME":
            text = result["source"][line - 1].strip()
            add("dich", f"Dịch dòng {line}, {text}, thành {n} lệnh bytecode.", line=line)
        elif ops[at]["op"] == "RESUME":
            add("dich", "Compiler bắt đầu dịch. RESUME đánh dấu điểm bắt đầu, có ở mọi chương trình.")
        else:
            add("dich", "Thêm hai lệnh kết thúc. Dịch xong cả file rồi mới bắt đầu chạy.")
        at = end

    def fail(pc, line, exc):
        add("chay", f"{type(exc).__name__}: {exc}. Chương trình dừng ngay tại lệnh này.", pc, line, error=True)

    for pc, ins in enumerate(ops):
        op, arg, line, val = ins["op"], ins["arg"], ins["line"], ins["val"]
        step = lambda say, **kw: add("chay", say, pc, line, **kw)
        if op == "RESUME":
            state["ran"] += 1
            step("Máy ảo bắt đầu chạy từ lệnh đầu tiên. RESUME không tính toán gì.")
        elif op in ("LOAD_CONST", "LOAD_SMALL_INT"):
            stack.append(val)
            state["ran"] += 1
            step("Hết code của bạn. Đặt None lên stack để trả về." if line == 0 else f"Đặt {show(val)} lên đỉnh stack.")
        elif op == "LOAD_NAME":
            if val in names:
                stack.append(names[val])
                say = f"Tìm tên {val} trong bảng tên, đặt giá trị {show(names[val])} lên stack."
            elif val in BUILTINS:
                stack.append(BUILTINS[val])
                say = f"Tìm tên {val}. Bạn không đặt tên này, nó là hàm có sẵn của Python. Đặt hàm lên stack."
            elif val == "input":
                result["error"] = "Máy ảo này chưa nhận input(). Hãy gán giá trị trực tiếp."
                return result
            elif hasattr(builtins, val):
                result["error"] = f"Máy ảo này chưa có {val}. Nó mới hiểu print, int, str, len và abs."
                return result
            else:
                fail(pc, line, NameError(f"name '{val}' is not defined"))
                break
            state["ran"] += 1
            step(say)
        elif op == "STORE_NAME":
            names[val] = stack.pop()
            state["ran"] += 1
            step(f"Lấy {show(names[val])} khỏi stack và gắn tên {val} cho nó.", changed=val)
        elif op == "BINARY_OP" and arg in OPS:
            a, b = stack[-2], stack[-1]
            if arg == "*" and repeat_size(a, b) > 2000:
                result["error"] = "Kết quả quá dài để vẽ. Thử số nhỏ hơn."
                return result
            step(f"Sắp chạy phép {arg}. Máy ảo sẽ lấy hai giá trị trên cùng khỏi stack: {show(a)} và {show(b)}.",
                 ask=question(a, b, arg, pc))
            try:
                value = OPS[arg](a, b)
            except Exception as exc:
                fail(pc, line, exc)
                break
            del stack[-2:]
            stack.append(value)
            state["ran"] += 1
            step(f"Tính xong, đặt kết quả {show(value)} lại lên stack.")
        elif op == "PUSH_NULL":
            stack.append(NULL)
            state["ran"] += 1
            step("Đặt một ô trống lên stack. Đây là quy ước để chuẩn bị gọi hàm.")
        elif op == "CALL":
            n = int(ins["val"] or 0)
            args = stack[len(stack) - n:]
            fn = stack[len(stack) - n - 2]
            try:
                with redirect_stdout(out):
                    value = fn(*args)
            except Exception as exc:
                fail(pc, line, exc)
                break
            del stack[len(stack) - n - 2:]
            stack.append(value)
            state["ran"] += 1
            what = ", ".join(show(a) for a in args)
            step(f"Gọi {show(fn)}({what}). " + ("Chữ hiện ra ở ô Kết quả. print trả về None." if fn is print
                                                 else f"Kết quả {show(value)} nằm trên stack."))
        elif op == "POP_TOP":
            stack.pop()
            state["ran"] += 1
            step("Không ai cần None này, bỏ nó khỏi stack.")
        elif op == "RETURN_VALUE":
            stack.pop()
            state["ran"] += 1
            step(f"Chương trình kết thúc sau {state['ran']} lệnh bytecode.")
        else:
            result["error"] = (f"Máy ảo này mới hiểu phép gán, + - * // % / và print. "
                               f"Code của bạn sinh ra lệnh {op}, sẽ học ở bài sau.")
            return result
    result["frames"] = frames
    return result


def trace_json(source):
    return json.dumps(trace(source), ensure_ascii=False)
