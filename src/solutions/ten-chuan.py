def chuan(ten):
    ten = ten.lower().replace("_", "-").replace(".", "-")
    return "-".join(p for p in ten.split("-") if p)
