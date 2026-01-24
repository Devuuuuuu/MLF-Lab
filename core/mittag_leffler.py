import mpmath as mp

def mittag_leffler(alpha, beta, z, terms=50):

    if alpha <= 0:
        raise ValueError("alpha must be > 0")

    result = mp.mpf(0)

    for k in range(terms):
        result += (z ** k) / mp.gamma(alpha * k + beta)

    return result
