import ast
import operator as op

PHEP = {ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul, ast.Div: op.truediv, ast.FloorDiv: op.floordiv, ast.Mod: op.mod, ast.Pow: op.pow}  #: Danh sách phép được phép. Mọi thứ khác đều bị từ chối, thay vì đi tìm từng thứ nguy hiểm để cấm.

def tinh(s):
    def di(n):
        if isinstance(n, ast.Constant) and type(n.value) in (int, float):
            return n.value
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -di(n.operand)
        if isinstance(n, ast.BinOp) and type(n.op) in PHEP:
            a, b = di(n.left), di(n.right)
            if isinstance(n.op, ast.Pow) and abs(b) > 100:  #: Số mũ khổng lồ không độc hại nhưng đủ làm máy đứng.
                raise ValueError("số mũ quá lớn")
            return PHEP[type(n.op)](a, b)
        raise ValueError(f"không cho phép {type(n).__name__}")  #: Gọi hàm, đọc thuộc tính, tên biến đều rơi xuống đây.

    try:
        cay = ast.parse(s, mode="eval")  #: `ast.parse` chỉ **đọc** biểu thức thành cây, không chạy nó.
    except SyntaxError as e:
        raise ValueError("biểu thức sai cú pháp") from e
    return di(cay.body)
