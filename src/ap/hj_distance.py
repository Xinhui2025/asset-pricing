import numpy as np

def hj_distance(y, x, p):
    """
    y : (T,)   候选 SDF 的时间序列
    x : (T, N) 支付（这里是超额收益，小数）
    p : (N,)   价格（超额收益时为 0）
    返回 delta（标量）
    """

    T = y.shape[0]
    N = x.shape[1]
    assert x.shape[0] == T, "y 和 x 的期数不一致"
    
    Eyx = (x.T @ y) / T
    g = Eyx - p
    Exx = (x.T @ x) / T

    delta = np.sqrt(
        g @ np.linalg.solve(Exx,g)
    )

    return delta

