def do(he):
    def p(x):
        if isinstance(x, (int, float)):
            return x
        ps = [p(y) for y in x[-1]]
        can = {"noi": len(ps), "song": 1}.get(x[0], x[1])
        d = [1.0]
        for q in ps:
            d = [(d[j] * (1 - q) if j < len(d) else 0) + (d[j - 1] * q if j else 0) for j in range(len(d) + 1)]
        return sum(d[can:])

    a = p(he)
    return round(a, 6), round((1 - a) * 43200, 1)
