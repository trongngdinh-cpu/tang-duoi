def xen_ke(a, b):
    if not a or not b:
        return [a + b]
    return [[a[0]] + r for r in xen_ke(a[1:], b)] + [[b[0]] + r for r in xen_ke(a, b[1:])]
