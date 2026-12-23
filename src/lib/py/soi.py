"""Đọc code của người học và nói trúng chỗ sai, thay cho một câu chung chung.
Ba việc: lỗi mang từ C++ sang, kết quả sai có dấu hiệu gì, và vòng lặp nào không bao giờ dừng."""
import ast
import builtins
import difflib
import re

KIEU = r"(?:const\s+)?(?:unsigned\s+)?(?:int|long(?:\s+long)?|float|double|bool|char|string|auto|void|size_t|vector\s*<[^>]*>|map\s*<[^>]*>)"
# (mẫu trên dòng lỗi, lời khuyên)
CU_PHAP = [
    (r"^\s*(?:for|while)\s*\(.*;.*\)", "Vòng `for` kiểu C++ không có trong Python. Đếm từ 0 tới n - 1 thì viết `for i in range(n):`."),
    (r"\+\+", "Python không có `i++`. Viết `i += 1`."),
    (r"(?<!-)--(?!-)", "Python không có `i--`. Viết `i -= 1`."),
    (r"&&", "`&&` của C++ trong Python là chữ `and`."),
    (r"\|\|", "`||` của C++ trong Python là chữ `or`."),
    (r"\belse\s+if\b", "`else if` trong Python viết liền thành `elif`."),
    (r"^\s*do\s*\{", "Python không có `do ... while`. Dùng `while True:` rồi `break` khi đủ."),
    (r"^\s*(?:switch|case)\b", "Dùng `if`, `elif`, `else` thay cho `switch`."),
    (r"\bcout\b|\bcin\b|\bprintf\s*\(|\bstd::", "In ra bằng `print(...)`, đọc vào bằng `input()`."),
    (r"^\s*#include|^\s*using\s+namespace", "Python không cần `#include`. Muốn lấy thư viện thì dùng `import`."),
    (r"[)\w]\s*\{\s*$|^\s*\}", "Python không dùng `{ }` để gom khối lệnh. Cuối dòng đặt dấu `:`, rồi thụt phần bên trong vào 4 dấu cách."),
    (r"^\s*" + KIEU + r"\s+\w+\s*(?:=|;|$|\()", "Python không ghi kiểu trước tên. Viết thẳng `ten = giá trị`."),
    (r"^\s*//|;\s*//|//\s*[^\W\d]\w*\s+[^\W\d]\w*", "Ghi chú trong Python bắt đầu bằng `#`. Còn `//` là phép chia lấy phần nguyên."),
    (r"/\*|\*/", "Ghi chú trong Python bắt đầu bằng `#`, không có `/* */`."),
    (r"(?<![=!<>])!(?!=)\s*[\w(]", "`!` của C++ trong Python là chữ `not`."),
    (r"\?[^:]*:", "Python không có `a ? b : c`. Viết `b if a else c`."),
    (r"->\s*\w+\s*\(|\bnew\s+\w+", "Tạo object thì gọi thẳng tên class, không có `new`. Vào thuộc tính luôn dùng dấu chấm."),
]
MO_KHOI = r"^\s*(?:if|elif|else|for|while|def|class|try|except|finally|with|async)\b"
TEN_CPP = {"true": "`True`, viết hoa chữ đầu", "false": "`False`, viết hoa chữ đầu", "null": "`None`", "NULL": "`None`", "nullptr": "`None`", "nil": "`None`",
           "cout": "`print(...)`", "cin": "`input()`", "printf": "`print(...)`", "endl": "`print`, nó tự xuống dòng", "this": "`self`",
           "string": "`str`", "vector": "`list`, viết `[]`", "swap": "`a, b = b, a`", "sqrt": "`x ** 0.5`, hoặc `math.sqrt` sau khi `import math`", "INT_MAX": "`float(\"inf\")`", "INT_MIN": "`float(\"-inf\")`", "strlen": "`len(...)`"}
THUOC_TINH = {"push_back": "`append`", "push": "`append`", "pop_back": "`pop`", "size": "`len(...)`", "length": "`len(...)`", "empty": "`not ds`, hoặc `len(ds) == 0`", "begin": "`ds[0]`", "end": "`ds[-1]`", "front": "`ds[0]`", "back": "`ds[-1]`", "top": "`ds[-1]`",
              "substr": "`s[a:b]`", "c_str": "chính chuỗi đó", "find_first_of": "`find`", "to_string": "`str(...)`", "contains": "`x in ds`", "has": "`x in ds`", "indexOf": "`index` hoặc `find`", "toUpperCase": "`upper`", "toLowerCase": "`lower`", "charAt": "`s[i]`"}


def _khong_chu(dong):
    """Bỏ phần trong nháy và sau dấu #, để chữ trong chuỗi không bị nhận nhầm là code"""
    dong = re.sub(r"\"[^\"]*\"|'[^']*'", '""', dong)
    return re.sub(r"#(?!include).*", "", dong)


def loi_cu_phap(code, exc):
    """Lời giải thích cho SyntaxError và IndentationError"""
    dong, so, msg = code.split("\n"), exc.lineno or 1, exc.msg or ""
    if msg.startswith("unterminated string") or msg.startswith("unterminated f-string") or "unterminated triple" in msg:
        return "Chuỗi mở nháy mà chưa đóng. Mở bằng nháy nào thì đóng bằng nháy đó, trên cùng một dòng."
    if msg.startswith("expected an indented block"):
        return "Dòng ngay trên kết thúc bằng dấu `:` nên phần bên dưới phải thụt vào 4 dấu cách. Chưa biết viết gì thì để tạm `pass`."
    if "unindent does not match" in msg:
        return "Dòng này thụt vào một mức không khớp với dòng nào ở trên. Thường do trộn 2, 3 và 4 dấu cách."
    if "unexpected indent" in msg:
        return "Dòng này thụt vào mà dòng trên không mở khối nào. Kéo nó ra ngang hàng với dòng trên."
    # Lỗi hay được báo ở dòng sau, nên xem cả dòng liền trước
    for k in (so, so - 1):
        if not 1 <= k <= len(dong):
            continue
        d = _khong_chu(dong[k - 1])
        for mau, loi in CU_PHAP:
            if re.search(mau, d):
                return (f"Dòng {k}: " if k != so else "") + loi
        if re.match(MO_KHOI, d) and not d.rstrip().endswith((":", ",", "(", "[", "{", "\\")) and not re.search(r":\s*\S", d):
            return f"Dòng {k} thiếu dấu hai chấm `:` ở cuối."
        if re.search(r"^\s*(?:if|elif|while)\b[^=]*[^=!<>]=[^=]", d) and k == so:
            return "Trong điều kiện, so sánh bằng nhau là `==`. Một dấu `=` là gán."
    m = re.match(r"'(.)' was never closed", msg)
    if m:
        return f"Dấu `{m[1]}` ở dòng {so} mở ra mà chưa đóng. Đếm lại số ngoặc mở và đóng trên dòng đó."
    if msg.startswith("unmatched"):
        return "Thừa một dấu đóng ngoặc, hoặc thiếu dấu mở tương ứng ở phía trước."
    if msg.startswith("invalid syntax. Perhaps you forgot a comma"):
        return "Giữa hai giá trị nằm cạnh nhau có thể đang thiếu dấu phẩy hoặc phép tính."
    if "outside function" in msg:
        return "`return` phải nằm trong một hàm. Kiểm tra thụt lề: có thể dòng này bị kéo ra ngoài `def`."
    if "cannot assign to" in msg:
        return "Bên trái dấu `=` phải là một cái tên. Muốn so sánh thì dùng `==`."
    return ""


def _ten_trong(cay):
    ten = set()
    for n in ast.walk(cay):
        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
            ten.add(n.id)
        elif isinstance(n, ast.arg):
            ten.add(n.arg)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            ten.add(n.name)
    return ten


def _cay(code):
    try:
        return ast.parse(code)
    except (SyntaxError, ValueError):
        return None


def loi_khi_chay(code, exc):
    """Lời giải thích cho lỗi nổ ra lúc chạy, dựa vào câu báo lỗi và code"""
    msg, cay = str(exc), _cay(code)
    if isinstance(exc, NameError) and not isinstance(exc, UnboundLocalError):
        m = re.search(r"name '(\w+)'", msg)
        if m:
            if m[1] in TEN_CPP:
                return f"`{m[1]}` là của C++. Trong Python là {TEN_CPP[m[1]]}."
            gan = difflib.get_close_matches(m[1], [x for x in (_ten_trong(cay) if cay else set()) | set(dir(builtins)) if x != m[1]], 1, 0.75)
            if gan:
                return f"Chưa có tên `{m[1]}`. Có phải bạn định viết `{gan[0]}`?"
            return f"Chưa có dòng nào gán `{m[1]}` trước khi dùng nó. Chữ thì phải đặt trong nháy."
    if isinstance(exc, UnboundLocalError):
        m = re.search(r"variable '(\w+)'", msg)
        if m:
            return f"Trong hàm có dòng gán `{m[1]}`, nên Python coi nó là biến của hàm, mà lúc đọc thì chưa được gán. Gán giá trị đầu cho nó trước vòng lặp."
    if isinstance(exc, AttributeError):
        m = re.search(r"'(\w+)' object has no attribute '(\w+)'", msg)
        if m and m[1] == "NoneType":
            return f"Thứ đứng trước dấu chấm đang là `None`. Hay gặp nhất: gán `ds = ds.append(x)` hoặc `ds = ds.sort()`, hai hàm này sửa tại chỗ và trả về `None`."
        if m and m[2] in THUOC_TINH:
            return f"`{m[1]}` của Python không có `{m[2]}`. Dùng {THUOC_TINH[m[2]]}."
        if m and m[1] == "tuple" and m[2] in ("append", "sort", "remove", "pop"):
            return "Tuple không sửa được. Cần thêm bớt thì dùng list, viết bằng ngoặc vuông."
    if isinstance(exc, TypeError):
        if re.search(r"can only concatenate str|unsupported operand type\(s\) for \+: '(int|float)' and 'str'", msg):
            return "Đang cộng chữ với số. Đổi số ra chữ bằng `str(x)`, hoặc đổi chữ ra số bằng `int(x)`, tùy bạn muốn nối hay muốn cộng."
        if "'NoneType'" in msg:
            return "Một giá trị đang là `None`. Tìm xem nó tới từ hàm nào: hàm đó có thể quên `return`, hoặc là `append`, `sort` vốn trả về `None`."
        if re.search(r"'(int|float)' object is not iterable", msg):
            return "Đang lặp qua một con số. Muốn lặp n lần thì viết `for i in range(n):`."
        if re.search(r"'(int|float)' object is not subscriptable", msg):
            return "Đang lấy phần tử `[...]` của một con số. Kiểm tra lại biến đó có phải list không."
        m = re.search(r"'(\w+)' object is not callable", msg)
        if m:
            che = sorted((_ten_trong(cay) if cay else set()) & {"sum", "list", "max", "min", "len", "str", "int", "set", "dict", "sorted", "range", "input", "type", "id", "all", "any"})
            return f"Bạn đã đặt biến tên `{che[0]}`, che mất hàm `{che[0]}` có sẵn. Đổi tên biến." if che else f"Có cặp ngoặc tròn đứng sau một giá trị kiểu `{m[1]}`, Python tưởng bạn đang gọi hàm. Lấy phần tử thì dùng ngoặc vuông."
        if "list indices must be integers" in msg:
            return "Chỉ số của list phải là số nguyên. Phép `/` luôn ra số thực, hãy dùng `//`."
        if "missing" in msg and "required positional argument" in msg:
            return "Gọi hàm mà đưa thiếu tham số. Đếm lại số tham số ở dòng `def` và ở chỗ gọi."
        if "positional argument" in msg and "were given" in msg:
            return "Gọi hàm mà đưa thừa tham số. Nếu là method thì có thể bạn quên `self` ở đầu."
        if "not supported between instances of" in msg:
            return "Đang so sánh lớn nhỏ giữa hai kiểu khác nhau. In `type(...)` của hai bên ra xem."
        if "unhashable type" in msg:
            return "Khóa của dict và phần tử của set phải là thứ không sửa được. Đổi list thành `tuple(...)` trước."
    if isinstance(exc, IndexError) and re.search(r"range\(\s*len\([^)]*\)\s*\+\s*1|<=\s*len\(", code):
        return "Chỉ số cuối cùng là `len(ds) - 1`. Bạn đang cho nó chạy tới `len(ds)`, thừa một ô."
    return ""


# ---------- Kết quả sai mà không báo lỗi ----------
def _ham(cay, ten):
    return next((n for n in ast.walk(cay) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == ten), None) if cay and ten else None


def _co_gia_tri(x):
    try:
        return True, ast.literal_eval(x)
    except (ValueError, SyntaxError, TypeError, MemoryError, RecursionError):
        return False, None


def _return_som(ham):
    """Dòng của `return` nằm trong vòng lặp ngay sau một dòng gom kết quả"""
    for lap in ast.walk(ham):
        if not isinstance(lap, (ast.For, ast.While)):
            continue
        for khoi in ast.walk(lap):
            for ten in ("body", "orelse"):
                ds = getattr(khoi, ten, None)
                if not isinstance(ds, list):
                    continue
                for truoc, sau in zip(ds, ds[1:]):
                    gom = isinstance(truoc, ast.AugAssign) or (isinstance(truoc, ast.Expr) and isinstance(truoc.value, ast.Call) and getattr(truoc.value.func, "attr", "") in ("append", "add", "extend"))
                    if gom and isinstance(sau, ast.Return):
                        return sau.lineno
        if lap.body and isinstance(lap.body[-1], ast.Return):
            return lap.body[-1].lineno
    return None


def soi_ket_qua(code, spec, ket_qua, da_in):
    """Nhiều nhất hai lời nhắc, dựa vào code và các test sai"""
    sai = [r for r in ket_qua if not r["ok"] and not r.get("luat")]
    if not sai or any(r["error"] for r in sai):
        return []
    cay, ra = _cay(code), []
    ham = _ham(cay, spec.get("entry"))
    dap = {t["name"]: t.get("expect") for t in spec["tests"]}
    cap = []
    for r in sai:
        a, b = _co_gia_tri(r["got"]), _co_gia_tri(dap.get(r["name"]) or "")
        if a[0] and b[0]:
            cap.append((a[1], b[1]))
    if spec["mode"] == "script":
        if any(r["got"] == "không in gì" for r in sai):
            ra.append("Chương trình chạy xong mà chưa in gì. Kết quả phải đưa ra bằng `print(...)`.")
        return ra
    tra_none = [r for r in sai if r["got"] == "None" and (dap.get(r["name"]) or "x") != "None"]
    if tra_none and ham:
        co_return = any(isinstance(n, ast.Return) and n.value is not None for n in ast.walk(ham))
        if not co_return and da_in.strip():
            ra.append("Hàm đã **in** kết quả ra màn hình nhưng không **trả về**, nên người gọi chỉ nhận được `None`. Thay `print(...)` cuối cùng bằng `return ...`.")
        elif not co_return:
            ra.append("Hàm chạy xong mà không có `return` nào, nên kết quả luôn là `None`.")
    if ham and not ra:
        dong = _return_som(ham)
        if dong:
            ra.append(f"`return` ở dòng {dong} nằm **trong** vòng lặp, nên hàm dừng ngay khi gặp nó, chưa đi hết các phần tử. Kéo nó ra ngang hàng với chữ `for` hoặc `while`.")
        elif tra_none:
            ra.append(f"Với test \"{tra_none[0]['name']}\", hàm đi hết mà không gặp `return` nào nên ra `None`. Nhánh nào của bạn chưa có `return`?")
    if cay:
        for n in ast.walk(cay):
            if isinstance(n, ast.Assign) and isinstance(n.value, ast.Call) and getattr(n.value.func, "attr", "") in ("append", "sort", "reverse", "extend", "insert", "remove"):
                ra.append(f"Dòng {n.lineno} gán kết quả của `{n.value.func.attr}`. Hàm này sửa list tại chỗ và trả về `None`. Gọi nó trên một dòng riêng, đừng gán.")
                break
    if cap and len(ra) < 2:
        so = all(isinstance(x, (int, float)) and not isinstance(x, bool) for c in cap for x in c)
        if all(isinstance(a, str) and not isinstance(b, str) and a == str(b) for a, b in cap):
            ra.append("Giá trị đúng nhưng đang là **chữ**. Bỏ `str(...)`, hoặc đổi sang số bằng `int(...)`.")
        elif all(type(a) is not type(b) and isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)) and list(a) == list(b) for a, b in cap):
            ra.append(f"Các phần tử đều đúng, chỉ khác kiểu: đề cần `{type(cap[0][1]).__name__}`, bạn trả về `{type(cap[0][0]).__name__}`.")
        elif so and len(cap) > 1 and len({a - b for a, b in cap}) == 1 and abs(cap[0][0] - cap[0][1]) == 1:
            ra.append("Test nào sai cũng lệch đúng 1. Xem lại hai đầu của `range`, dấu `<` hay `<=`, và giá trị lúc bắt đầu đếm.")
        elif so and all(isinstance(a, float) and isinstance(b, int) and int(a) == b for a, b in cap):
            ra.append("Phần nguyên đã đúng. Phép `/` luôn ra số thực, chia lấy phần nguyên là `//`.")
        elif so and all(a == -b and a for a, b in cap):
            ra.append("Độ lớn đúng, ngược dấu. Xem lại phép trừ nào đang đảo hai vế.")
        elif all(isinstance(a, list) and isinstance(b, list) for a, b in cap):
            if all(len(a) == len(b) and a != b and a == b[::-1] for a, b in cap):
                ra.append("Đúng các phần tử nhưng ngược thứ tự.")
            elif all(len(a) == len(b) and sorted(map(repr, a)) == sorted(map(repr, b)) for a, b in cap):
                ra.append("Đủ phần tử nhưng sai thứ tự. Đọc lại đề xem thứ tự được tính theo gì.")
            elif all(b[:len(a)] == a and len(a) == len(b) - 1 for a, b in cap):
                ra.append("Thiếu đúng phần tử cuối. Hay gặp: vòng lặp xong rồi mà quên cất phần còn lại đang gom dở.")
            elif all(b[1:] == a and b for a, b in cap):
                ra.append("Thiếu đúng phần tử đầu. Vòng lặp có đang bắt đầu từ 1 không?")
    if ham and len(ra) < 2:
        dung = {n.id for n in ast.walk(ham) if isinstance(n, ast.Name)}
        bo = [a.arg for a in ham.args.args if a.arg not in dung and a.arg != "self"]
        if bo:
            ra.append(f"Tham số `{bo[0]}` chưa được dùng ở đâu trong hàm. Đề đưa nó vào để làm gì?")
    if not ra and len(sai) == 1 and len(ket_qua) > 2:
        ra.append(f"Các test khác đều qua, chỉ còn \"{sai[0]['name']}\". Lấy đúng đầu vào đó, tính tay từng dòng code của bạn.")
    return ra[:2]


def soi_lap(code):
    """Vì sao code có thể chạy mãi. Tính trước khi chạy, vì lúc bị treo thì không hỏi Python được nữa"""
    cay = _cay(code)
    if not cay:
        return ""
    for w in ast.walk(cay):
        if not isinstance(w, ast.While):
            continue
        thoat = any(isinstance(n, (ast.Break, ast.Return, ast.Raise)) for n in ast.walk(w))
        hoi = {n.id for n in ast.walk(w.test) if isinstance(n, ast.Name)} - {"len", "min", "max", "abs", "sum", "any", "all", "int"}
        if isinstance(w.test, ast.Constant):
            if not thoat:
                return f"Vòng `while` ở dòng {w.lineno} luôn đúng mà bên trong không có `break` hay `return` nào."
            continue

        def doi(nut, co_dieu_kien=False):
            """Các tên bị đổi trong thân: (tên, có nằm trong if không)"""
            for n in ast.iter_child_nodes(nut):
                trong_if = co_dieu_kien or isinstance(n, (ast.If, ast.Try))
                if isinstance(n, (ast.Assign, ast.AugAssign, ast.AnnAssign, ast.NamedExpr, ast.For)):
                    dich = n.targets if isinstance(n, ast.Assign) else [n.target]
                    for t in dich:
                        for x in ast.walk(t):
                            if isinstance(x, ast.Name):
                                yield x.id, co_dieu_kien
                if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute):
                    for x in ast.walk(n.func.value):
                        if isinstance(x, ast.Name):
                            yield x.id, co_dieu_kien
                if isinstance(n, ast.Call) and getattr(n.func, "id", "") not in dir(builtins):
                    for a in n.args:
                        if isinstance(a, ast.Name):
                            yield a.id, co_dieu_kien
                if isinstance(n, ast.Delete):
                    for x in ast.walk(n):
                        if isinstance(x, ast.Name):
                            yield x.id, co_dieu_kien
                yield from doi(n, trong_if)

        thay = [d for s in w.body for d in doi(ast.Module(body=[s], type_ignores=[]))]
        lien = [d for d in thay if d[0] in hoi]
        if hoi and not lien and not thoat:
            return f"Vòng `while` ở dòng {w.lineno} hỏi về `{sorted(hoi)[0]}`, nhưng bên trong không có dòng nào đổi nó, nên câu trả lời không bao giờ khác đi."
        if lien and all(d[1] for d in lien):
            return f"Vòng `while` ở dòng {w.lineno}: `{lien[0][0]}` chỉ được đổi bên trong `if`. Lượt nào `if` sai thì nó đứng yên, và vòng lặp kẹt ở đó."
    if any(isinstance(n, ast.While) for n in ast.walk(cay)):
        return "Sau mỗi lượt `while`, thứ nằm trong điều kiện có chắc chắn tiến dần tới lúc sai không? Thử tính tay ba lượt đầu."
    return "Code không có `while` nên khó mà lặp mãi. Khả năng cao là quá nhiều phép tính: đếm xem với n lớn thì vòng lặp trong cùng chạy bao nhiêu lần."


# ---------- Luật của đề ----------
NUT = {"for": (ast.For, ast.AsyncFor, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp), "while": (ast.While,), "class": (ast.ClassDef,), "global": (ast.Global,), "if": (ast.If, ast.IfExp), "and/or": (ast.BoolOp,)}
PHEP = {"**": ast.Pow, "+": ast.Add, "/": (ast.Div, ast.FloorDiv), "@": ast.MatMult}


def tim_cam(code, cam):
    """Chỗ đầu tiên dùng thứ đề không cho. `ten`: gọi hay nhắc tên đó, `.ten`: method, `import x`: thư viện, `a.b`: thuộc tính của module"""
    cay = _cay(code)
    if not cay:
        return None
    for n in ast.walk(cay):
        for c in cam:
            dong = getattr(n, "lineno", 0)
            if c in NUT and isinstance(n, NUT[c]):
                return c, dong
            if c in PHEP and isinstance(n, (ast.BinOp, ast.AugAssign)) and isinstance(n.op, PHEP[c]):
                return c, dong
            if c.startswith("import "):
                goc = c[7:]
                ten = [a.name for a in n.names] if isinstance(n, ast.Import) else [n.module or ""] if isinstance(n, ast.ImportFrom) else []
                if any(t == goc or t.startswith(goc + ".") for t in ten):
                    return goc, dong
            elif c.startswith("."):
                if isinstance(n, ast.Attribute) and n.attr == c[1:]:
                    return c[1:], dong
            elif "." in c:
                if isinstance(n, ast.Attribute) and ast.unparse(n).startswith(c):
                    return c, dong
            elif isinstance(n, ast.Name) and n.id == c and isinstance(n.ctx, ast.Load):
                return c, dong
    return None


def viet_that(code, spec):
    """Có phải một lần thử thật không: hàm hay class đề cần đã có, và bên trong không chỉ là chỗ trống"""
    cay = _cay(code)
    if not cay:
        return len([d for d in code.split("\n") if d.strip() and not d.strip().startswith("#")]) >= 3
    than = cay.body
    if spec.get("entry"):
        nut = next((n for n in cay.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n.name == spec["entry"]), None)
        if not nut:
            return False
        than = [m for f in nut.body if isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef)) for m in f.body] if isinstance(nut, ast.ClassDef) else nut.body
    that = [n for n in than if not isinstance(n, ast.Pass) and not (isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant))]
    return any(not (isinstance(n, ast.Return) and (n.value is None or isinstance(n.value, ast.Constant) or (isinstance(n.value, ast.UnaryOp) and isinstance(n.value.operand, ast.Constant)))) for n in that)
