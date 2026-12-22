def loai(y):
    if y is None:
        return "unsupervised"
    if all(isinstance(v, (str, bool)) for v in y):
        return "classification"
    if all(float(v).is_integer() for v in y) and len(set(y)) <= 10:
        return "classification"
    return "regression"
