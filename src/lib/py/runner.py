"""Chấm code của người học. Trả về JSON để giao diện hiển thị."""
import ast
import asyncio
import base64
import builtins
import importlib
import io
import json
import os
import re
import sys
import time
import traceback
import warnings
from contextlib import redirect_stderr, redirect_stdout
from importlib.machinery import PathFinder

FRIENDLY = {
    "IndentationError": "Thụt lề chưa đúng. Trong Python, thụt lề thay cho cặp { } của C++.",
    "TabError": "Đang trộn dấu Tab với dấu cách. Chỉ dùng 4 dấu cách.",
    "SyntaxError": "Python không đọc được dòng này. Kiểm tra dấu hai chấm, ngoặc và dấu nháy.",
    "NameError": "Dùng một tên chưa được gán. Kiểm tra chính tả, hoa thường.",
    "UnboundLocalError": "Dùng biến trong hàm trước khi gán cho nó.",
    "TypeError": "Kiểu dữ liệu không hợp với phép tính hoặc hàm này. Kiểm tra xem có đang trộn string với số không.",
    "ValueError": "Kiểu thì đúng nhưng giá trị không dùng được, ví dụ int(\"abc\").",
    "IndexError": "Truy cập vị trí nằm ngoài list.",
    "ZeroDivisionError": "Chia cho 0.",
    "RecursionError": "Hàm gọi lại chính nó quá nhiều lần mà không dừng.",
    "EOFError": "Gọi input() nhiều hơn số dòng được nhập vào.",
    "KeyError": "Dict không có key này. Kiểm tra bằng `in` hoặc dùng .get().",
    "AttributeError": "Object này không có thuộc tính hoặc method đó. Kiểm tra chính tả, và xem object có phải None không.",
    "StopIteration": "Gọi next() khi iterator đã hết phần tử.",
    "FileNotFoundError": "Không thấy file. Kiểm tra tên và thư mục đang đứng.",
    "ModuleNotFoundError": "Không tìm thấy module này. Kiểm tra tên, hoặc nó chưa được cài.",
    "JSONDecodeError": "Chữ này không phải JSON đúng dạng.",
    "AssertionError": "Một điều kiện assert không đúng.",
    "RuntimeError": "Python không cho làm việc này ở trạng thái hiện tại.",
}


class Clock:
    """Thay cho phần chờ mạng của hệ điều hành: trong trình duyệt chỉ có thể ngủ rồi dậy."""

    def select(self, timeout=None):
        if timeout:
            time.sleep(timeout)
        return []


class PageLoop(asyncio.BaseEventLoop):
    """Event loop của chính asyncio, chạy được trong trình duyệt. Trình duyệt vốn không cho code Python đứng chờ."""

    def __init__(self):
        super().__init__()
        self._selector = Clock()

    def _process_events(self, events):
        pass

    def _write_to_self(self):
        pass


def page_run(main, *, debug=None):
    outside = asyncio._get_running_loop()
    asyncio._set_running_loop(None)
    try:
        with asyncio.Runner(debug=debug, loop_factory=PageLoop) as r:
            return r.run(main)
    finally:
        asyncio._set_running_loop(outside)


asyncio.run = page_run

os.environ["MPLBACKEND"] = "agg"  # Matplotlib vẽ vào bộ nhớ, trang tự hiện ảnh
warnings.filterwarnings("ignore", message=r"The \w+ parameter as float was deprecated in Matplotlib")  # Matplotlib tự nhắc chính nó, người học không làm gì được
TOI_DA_ANH = 8


def don_giay_ve(code, anh):
    """Trước mỗi lần chạy: bỏ hình cũ, trả kiểu vẽ về mặc định, và cho plt.show() gửi hình ra trang"""
    if "matplotlib" not in code:
        return None
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        return None
    plt.close("all")
    plt.rcdefaults()

    def show(*_, **__):
        for so in plt.get_fignums():
            if len(anh) < TOI_DA_ANH:
                tep = io.BytesIO()
                plt.figure(so).savefig(tep, format="png", dpi=150, bbox_inches="tight")  # Giống Jupyter: chữ ở mép không bị cắt
                anh.append(base64.b64encode(tep.getvalue()).decode())
        plt.close("all")
    plt.show = show
    return plt


def describe(exc, code=""):
    name = type(exc).__name__
    line = None
    if isinstance(exc, SyntaxError):
        line = exc.lineno
    else:
        for fr in traceback.extract_tb(exc.__traceback__):
            if fr.filename == "bai.py":
                line = fr.lineno
    return {"type": name, "message": getattr(exc, "msg", None) or str(exc), "line": line,
            "friendly": ((loi_cu_phap if isinstance(exc, SyntaxError) else loi_khi_chay)(code, exc) if code else "") or FRIENDLY.get(name, "")}


class LookAgain:
    """Python nhớ danh sách file của một thư mục theo giờ sửa thư mục đó. Code vừa ghi may.py rồi import ngay
    trong cùng mili giây thì Python dùng danh sách cũ và báo không có module. Trước khi chịu thua thì xem lại một lần."""
    @staticmethod
    def find_spec(name, path=None, target=None):
        importlib.invalidate_caches()
        return PathFinder.find_spec(name, path, target)


sys.meta_path[:] = [f for f in sys.meta_path if getattr(f, "__name__", "") != "LookAgain"]
sys.meta_path.insert(sys.meta_path.index(PathFinder) + 1, LookAgain)


def forget_own_modules():
    """Mỗi lần bấm chạy là một chương trình mới, nên quên các module lần trước nạp từ thư mục đang đứng"""
    here = os.getcwd() + os.sep
    for name, mod in list(sys.modules.items()):
        if (getattr(mod, "__file__", None) or "").startswith(here):
            del sys.modules[name]


def fake_input(lines, prompts):
    it = iter(lines)

    def _input(prompt=""):
        prompts.append(str(prompt))
        try:
            return next(it)
        except StopIteration:
            raise EOFError("EOF when reading a line") from None
    return _input


def run_script(code, stdin):
    forget_own_modules()
    out, prompts = io.StringIO(), []
    real = builtins.input
    builtins.input = fake_input(stdin, prompts)
    try:
        with redirect_stdout(out), redirect_stderr(out):
            exec(compile(code, "bai.py", "exec"), {"__name__": "__main__"})
        return out.getvalue(), None
    except SystemExit:
        return out.getvalue(), None
    except BaseException as exc:
        return out.getvalue(), describe(exc, code)
    finally:
        builtins.input = real


def clean(text):
    return re.sub(r"\s+", " ", text).strip()


def xet_luat(code, t):
    """Test cuối của những đề có câu "không dùng ...". Đọc code, không chạy"""
    thay = tim_cam(code, t["cam"])
    return {"name": t["name"], "ok": not thay, "error": None, "luat": True,
            "got": f"thấy {thay[0]} ở dòng {thay[1]}" if thay else "đúng luật"}


def grade_script(code, tests, notify):
    results = []
    for t in tests:
        if "cam" in t:
            results.append(xet_luat(code, t))
            continue
        notify(t["name"])
        text, err = run_script(code, t["stdin"])
        lines = [x for x in text.split("\n") if x.strip()]
        whole = "\n" in t["expect"]
        got = " ⏎ ".join(clean(x) for x in (lines if whole else lines[-1:]))
        ok = err is None and got == " ⏎ ".join(clean(x) for x in t["expect"].split("\n"))
        results.append({"name": t["name"], "ok": ok, "error": err,
                        "got": f"{err['type']}" if err else (got or "không in gì")})
    return results


def same(a, b):
    """So kết quả với đáp án. Số thực cho phép lệch rất nhỏ, mảng NumPy đổi về list"""
    if hasattr(a, "tolist") and not isinstance(a, (list, tuple)):
        a = a.tolist()
    if isinstance(a, bool) or isinstance(b, bool):
        return isinstance(a, bool) and isinstance(b, bool) and a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and (isinstance(a, float) or isinstance(b, float)):
        return a == b or abs(a - b) <= 1e-6 * max(1.0, abs(a), abs(b)) or (a != a and b != b)
    if isinstance(a, (list, tuple)) and type(a) is type(b):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(v, b[k]) for k, v in a.items())
    return a == b


def grade_function(code, entry, tests, notify):
    forget_own_modules()
    ns, out = {"__name__": "bai"}, io.StringIO()
    notify("Đọc file")
    try:
        with redirect_stdout(out):
            exec(compile(code, "bai.py", "exec"), ns)
    except BaseException as exc:
        err = describe(exc, code)
        return [{"name": t["name"], "ok": False, "error": err, "got": err["type"]} for t in tests], out.getvalue()
    fn = ns.get(entry)
    if not callable(fn):
        err = {"type": "NameError", "line": None, "message": f"Không thấy hàm {entry}",
               "friendly": f"Bài chấm tìm hàm tên {entry}. Đừng đổi tên hàm."}
        return [{"name": t["name"], "ok": False, "error": err, "got": "thiếu hàm"} for t in tests], out.getvalue()
    results = []
    for t in tests:
        if "cam" in t:
            results.append(xet_luat(code, t))
            continue
        notify(t["name"])
        try:
            with redirect_stdout(out):
                if "check" in t:
                    env = {"fn": fn, "ns": ns, "same": same}
                    exec(t["check"], env)
                    ok, got = True, "đúng"
                else:
                    raw = t["args"]
                    args = ast.literal_eval(f"({raw},)") if isinstance(raw, str) and raw.strip() else [ast.literal_eval(a) for a in raw]
                    value, want = fn(*args), ast.literal_eval(t["expect"])
                    ok, got = same(value, want), repr(value)
            results.append({"name": t["name"], "ok": bool(ok), "got": got, "error": None})
        except AssertionError as exc:
            results.append({"name": t["name"], "ok": False, "got": str(exc) or "sai", "error": None})
        except BaseException as exc:
            err = describe(exc, code)
            results.append({"name": t["name"], "ok": False, "got": err["type"], "error": err})
    return results, out.getvalue()


def grade_json(code, spec_json, notify):
    spec = json.loads(spec_json)
    if spec["mode"] == "script":
        results, out = grade_script(code, spec["tests"], notify), ""
    else:
        results, out = grade_function(code, spec["entry"], spec["tests"], notify)
    try:
        meo = soi_ket_qua(code, spec, results, out)
    except Exception:  # soi chỉ để giúp thêm, hỏng thì thôi, không được làm hỏng bài chấm
        meo = []
    return json.dumps({"results": results, "out": out[-2000:], "meo": meo, "that": viet_that(code, spec)}, ensure_ascii=False)


def run_json(code, stdin_json):
    anh = []
    plt = don_giay_ve(code, anh)
    text, err = run_script(code, json.loads(stdin_json))
    ra = {"out": text[-4000:], "error": err}
    if anh:
        ra["anh"] = anh
    if plt and plt.get_fignums() and not err:
        ra["nhac"] = "Có hình đã vẽ nhưng chưa hiện ra. Thêm `plt.show()` ở cuối."
        plt.close("all")
    return json.dumps(ra, ensure_ascii=False)
