import numpy as np
import pytest
from ap.sdf import price_return

pi = np.array([1/2,1/3,1/6])
m = np.array([1.2,0.95,0.7])
x = np.array([2,4,6])

def test_shape_mismatch():
    x_bad = np.array([2,4])
    with pytest.raises(ValueError):
        price_return(pi,m,x_bad)


def test_pi_sum_not_one():
    pi_bad = np.array([1/2,1/3,1/3])
    with pytest.raises(ValueError):
        price_return(pi_bad,m,x)

def test_m_nonpositive():
    m_bad = np.array([1.2,0.0,0.7])
    with pytest.raises(ValueError):
        price_return(pi,m_bad,x)

def test_pi_negative():
    pi_bad = np.array([0.6,0.6,-0.2])
    with pytest.raises(ValueError,match="pi 必须大于等于0"):
        price_return(pi_bad,m,x)

def test_price_nonpositive():
    x_bad = np.array([-2,-4,-6])
    with pytest.raises(ValueError,match="price 必须大于0"):
        price_return(pi,m,x_bad)

def test_riskfree_asset():
    x_equal = np.array([1,1,1])
    res = price_return(pi,m,x_equal)
    assert np.isclose(res["risk_premium"], 0, atol=1e-10), "风险溢价不接近0"
    assert np.isclose(res["Er"], res["rf"], atol=1e-10), "期望收益不接近无风险利率"
    
    