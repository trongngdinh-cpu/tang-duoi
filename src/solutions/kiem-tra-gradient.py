import numpy as np

def sai_o_dau(loss, p, g, mau=5, hat=0):
    r, ra, h = np.random.default_rng(hat), {}, 1e-5
    for k, W in p.items():
        ra[k] = 0.0
        for j in r.choice(W.size, min(mau, W.size), replace=False):
            i = np.unravel_index(j, W.shape)
            cu = W[i]
            W[i] = cu + h  #: Nhích một tham số lên một chút, rồi xuống một chút, đo loss ở hai bên.
            cao = loss()
            W[i] = cu - h
            thap = loss()
            W[i] = cu  #: Trả lại giá trị cũ, nếu không mọi phép đo sau đều sai.
            do = (cao - thap) / (2 * h)
            ra[k] = max(ra[k], float(abs(do - g[k][i]) / max(1e-8, abs(do) + abs(g[k][i]))))  #: So theo tỉ lệ chứ không theo hiệu, vì gradient có thể rất nhỏ.
    return ra
