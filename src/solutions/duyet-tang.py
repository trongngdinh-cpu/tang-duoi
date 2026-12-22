from collections import deque

class Nut:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def cac_tang(goc):
    q, ra = deque([goc] if goc else []), []
    while q:
        tang = []
        for _ in range(len(q)):
            nut = q.popleft()
            tang.append(nut.val)
            q.extend(c for c in (nut.left, nut.right) if c)
        ra.append(tang)
    return ra
