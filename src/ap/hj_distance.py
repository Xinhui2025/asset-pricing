import warnings

import numpy as np

COND_MAX = 1e8   # 条件数阈值：超过时约剩不到 8 位有效数字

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

    # Q19：solve 只在精确奇异时报错；接近奇异时静默返回不可靠的结果，故检查条件数
    kappa = np.linalg.cond(Exx)
    if kappa > COND_MAX:
        warnings.warn(f"E(xx') 接近奇异：条件数 {kappa:.2e} > {COND_MAX:.0e}，delta 可能不可靠", RuntimeWarning, stacklevel=2)

    delta = np.sqrt(
        g @ np.linalg.solve(Exx,g)
    )

    return delta

