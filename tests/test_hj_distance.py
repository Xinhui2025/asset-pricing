import warnings

import numpy as np
import pytest

from ap.hj_distance import hj_distance


def _data():
    rng = np.random.default_rng(0)
    x = rng.normal(0.01, 0.05, size=(200, 2))
    return np.ones(200), x, np.zeros(2)


def test_no_warning_when_well_conditioned():
    y, x, p = _data()
    with warnings.catch_warnings():
        warnings.simplefilter("error")          # 有任何警告即失败
        hj_distance(y, x, p)


def test_warns_when_near_singular():
    y, x, p = _data()
    x_bad = np.column_stack([x[:, 0], x[:, 0] + 1e-9 * x[:, 1]])   # 两列几乎相同
    with pytest.warns(RuntimeWarning, match="接近奇异"):
        hj_distance(y, x_bad, p)


def test_value_unchanged():
    # 加检查不改变数值：与直接按公式计算一致
    y, x, p = _data()
    g = x.T @ y / len(y) - p
    expected = np.sqrt(g @ np.linalg.solve(x.T @ x / len(y), g))
    assert hj_distance(y, x, p) == pytest.approx(expected, rel=1e-12)
