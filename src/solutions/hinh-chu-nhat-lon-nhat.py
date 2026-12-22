def lon_nhat(cot):
    st, tot = [], 0
    for i, h in enumerate(cot + [0]):
        while st and cot[st[-1]] >= h:
            cao = cot[st.pop()]
            trai = st[-1] + 1 if st else 0
            tot = max(tot, cao * (i - trai))
        st.append(i)
    return tot
