import ast

CAP = [(ast.Lt, "<", ast.LtE, "<="), (ast.Gt, ">", ast.GtE, ">="), (ast.Eq, "==", ast.NotEq, "!="),
       (ast.Add, "+", ast.Sub, "-"), (ast.Mult, "*", ast.Div, "/"), (ast.And, "and", ast.Or, "or")]
DOI = {a: (b, x, y) for a, x, b, y in CAP} | {b: (a, y, x) for a, x, b, y in CAP}

def dot_bien(code, ten, thu):
    def nap(cay):
        ns = {}
        exec(compile(cay, "dot_bien", "exec"), ns)
        return ns[ten]

    if not thu(nap(ast.parse(code))):  #: Bộ test phải xanh trên code gốc trước đã.
        raise ValueError("bộ test phải qua hết trên code gốc trước")
    cho = []
    for i, n in enumerate(ast.walk(ast.parse(code))):
        if isinstance(n, ast.Compare):
            cho += [(i, j, n.lineno, *DOI[type(o)][1:]) for j, o in enumerate(n.ops) if type(o) in DOI]
        elif isinstance(n, (ast.BinOp, ast.BoolOp)) and type(n.op) in DOI:
            cho.append((i, None, n.lineno, *DOI[type(n.op)][1:]))
        elif isinstance(n, ast.Constant) and type(n.value) is int:
            cho.append((i, None, n.lineno, n.value, n.value + 1))
    song = []
    for i, j, dong, cu, moi in cho:
        cay = ast.parse(code)
        n = list(ast.walk(cay))[i]
        if isinstance(n, ast.Compare):
            n.ops[j] = DOI[type(n.ops[j])][0]()  #: Cố tình làm sai một chỗ, ví dụ `<` thành `<=`.
        elif isinstance(n, ast.Constant):
            n.value += 1
        else:
            n.op = DOI[type(n.op)][0]()
        try:
            qua = bool(thu(nap(cay)))
        except Exception:
            qua = False
        if qua:  #: Code đã sai mà test vẫn xanh: bộ test có lỗ hổng ở đúng dòng này.
            song.append(f"dòng {dong}: {cu} thành {moi}")
    return round(1 - len(song) / len(cho), 3) if cho else 1.0, song
