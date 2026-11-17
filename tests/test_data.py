from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from ap.data import load_ff3

RAW = Path(__file__).resolve().parents[1] / "data" / "raw" / "F-F_Research_Data_Factors.csv"
pytestmark = pytest.mark.skipif(not RAW.exists(), reason="原始数据不入 Git，本机无文件时跳过")


def test_first_row_in_decimals():
    df = load_ff3(RAW)
    first = df.loc[pd.Period("1926-07", freq="M")]
    assert np.isclose(first["Mkt-RF"], 0.0289)
    assert np.isclose(first["RF"], 0.0022)


def test_monthly_only_no_missing():
    # 1203 个月对应 2026-10-27 下载的版本（192607–202609），更新数据后需同步修改
    df = load_ff3(RAW)
    assert df.index.is_unique and df.index.is_monotonic_increasing
    assert df.index[0] == pd.Period("1926-07", freq="M")
    assert df.index[-1] == pd.Period("2026-09", freq="M")
    assert len(df) == 1203
    assert not df.isna().any().any()


def test_matches_day01_mean():
    # 与 Day 1 结果核对：月度 Mkt-RF 均值 0.694%
    df = load_ff3(RAW)
    assert round(df["Mkt-RF"].mean() * 100, 3) == 0.694
