import numpy as np

def nguoc(x, gamma, G, eps=1e-5):
    s = np.sqrt(x.var(axis=0) + eps)
    xh = (x - x.mean(axis=0)) / s
    g = gamma * G
    dx = (g - g.mean(axis=0) - xh * (g * xh).mean(axis=0)) / s
    return dx, (G * xh).sum(axis=0), G.sum(axis=0)
