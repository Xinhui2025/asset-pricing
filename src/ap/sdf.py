import numpy as np

def price_return(pi,m,x):
    """
    参数
    ----
    pi:状态概率, 
    m:各状态的SDF取值,
    x:各状态的支付

    返回
    ----
    price:价格,
    rf:无风险总收益
    risk_premium:风险溢价
    Er:期望收益
    R:各状态总收益（支付/价格）

    异常
    ----
    当出现下列情况时抛出 ValueError：
    输入的三个数组形状不同，
    状态概率之和不为1，
    状态概率小于0，
    各状态的SDF取值小于等于0，
    价格小于等于0
    assert 在协方差公式与直接法不一致时触发 AssertionError
    """

    pi = np.array(pi,dtype=float)
    m = np.array(m,dtype=float)
    x = np.array(x,dtype=float)

    if not (pi.shape == m.shape == x.shape):
        raise ValueError("三个数组形状必须相同")   
    if not np.isclose(pi.sum(),1.0):
        raise ValueError("pi 之和必须为1")
    if not np.all(pi >= 0.0):
        raise ValueError("pi 必须大于等于0")
    if not np.all(m > 0.0):
        raise ValueError("m 必须大于0")


    price = np.sum(pi*m*x)
    if not price > 0.0:
        raise ValueError("price 必须大于0")
    
    Em = np.sum(pi*m)
    rf = 1 / Em
    r = x / price
    Er = np.sum(pi*r)
    risk_premium_direct = Er - rf
    covmr = np.sum(pi*m*r) - Em * Er
    risk_premium_indirect = -rf * covmr
    
    assert np.isclose(risk_premium_direct, risk_premium_indirect, rtol=0, atol=1e-10), "协方差公式与直接法不一致"


    return {
        "price": price,
        "rf": rf,
        "risk_premium": risk_premium_direct,
        "Er": Er,
        "R": r
    }