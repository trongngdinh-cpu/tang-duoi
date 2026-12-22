def nhan(A, B):
    if len(A[0]) != len(B):
        raise ValueError(f"không nhân được ({len(A)}, {len(A[0])}) với ({len(B)}, {len(B[0])})")
    return [[sum(x * y for x, y in zip(hang, cot)) for cot in zip(*B)] for hang in A]
