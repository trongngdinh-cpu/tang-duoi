def hop_le(s):
    cap, st = {")": "(", "]": "[", "}": "{"}, []
    for c in s:
        if c not in cap:
            st.append(c)
        elif not st or st.pop() != cap[c]:
            return False
    return not st
