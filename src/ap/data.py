import re
from pathlib import Path

import pandas as pd

FF3_COLS = ["Mkt-RF", "SMB", "HML", "RF"]


def load_ff3(path):
    """
    读取 Ken French 月度三因子 CSV（F-F_Research_Data_Factors.csv）

    参数
    ----
    path: CSV 文件路径

    返回
    ----
    DataFrame：索引为月度 PeriodIndex（名为 date），
    列为 Mkt-RF、SMB、HML、RF，单位为小数（原文件百分数已除以 100）

    处理
    ----
    自动定位以 ",Mkt-RF" 开头的表头行（不依赖固定 skiprows）；
    只保留日期为 6 位 YYYYMM 的月度行，即截去其后的年度表

    异常
    ----
    当出现下列情况时抛出 ValueError：
    找不到表头行，缺少所需列，出现缺失值，出现 -99.99 缺失代码
    """
    path = Path(path)
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    start = next((i for i, line in enumerate(lines)
                  if line.replace(" ", "").startswith(",Mkt-RF")), None)
    if start is None:
        raise ValueError("找不到以 ',Mkt-RF' 开头的表头行")

    df = pd.read_csv(path, skiprows=start)
    df.columns = [str(c).strip() for c in df.columns]
    df = df.rename(columns={df.columns[0]: "date"})

    missing = [c for c in FF3_COLS if c not in df.columns]
    if missing:
        raise ValueError(f"缺少列：{missing}")

    df["date"] = df["date"].astype(str).str.strip()
    df = df[df["date"].str.fullmatch(r"\d{6}")].copy()

    for col in FF3_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    if df[FF3_COLS].isna().any().any():
        raise ValueError("存在缺失值或无法解析的数值")
    if (df[FF3_COLS] <= -99.99).any().any():
        raise ValueError("存在 -99.99 缺失代码")

    df.index = pd.to_datetime(df["date"], format="%Y%m").dt.to_period("M")
    df.index.name = "date"
    return df[FF3_COLS] / 100
