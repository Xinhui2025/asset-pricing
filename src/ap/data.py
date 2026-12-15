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


FF6_COLS = ["SL", "SN", "SH", "BL", "BN", "BH"]
FF6_RAW = ["SMALL LoBM", "ME1 BM2", "SMALL HiBM", "BIG LoBM", "ME2 BM2", "BIG HiBM"]


FF6_TITLES = {
    "vw": "Average Value Weighted Returns -- Monthly",
    "ew": "Average Equal Weighted Returns -- Monthly",
}


def load_ff6(path, raw_cols=FF6_RAW, weighting="vw"):
    """
    读取 Ken French 2×3 六组合 CSV（6_Portfolios_2x3.csv）中的月度 VW 或 EW 收益表

    参数
    ----
    path: CSV 文件路径
    raw_cols: 原文件列名（6 个，依次对应 SL … BH）；默认为 BM 分组的列名，
              动量分组（6_Portfolios_ME_Prior_12_2.csv）传入 FF_MOM6_RAW
    weighting: "vw"（默认，价值加权）或 "ew"（等权）

    返回
    ----
    DataFrame：索引为月度 PeriodIndex（名为 date），
    列为 SL、SN、SH、BL、BN、BH，单位为小数（原文件百分数已除以 100）

    处理
    ----
    定位标题（FF6_TITLES[weighting]，即 "Average Value/Equal Weighted Returns -- Monthly"），
    下一行为列名；读到第一个空行为止（只取该月度表，不含另一种加权的表与年度表）；
    原列名 SMALL LoBM … BIG HiBM 依次改为 SL … BH

    异常
    ----
    weighting 不是 "vw" / "ew"、找不到标题、列名不符、出现缺失值或 -99.99 / -999 缺失代码时
    抛出 ValueError
    """
    if weighting not in FF6_TITLES:
        raise ValueError(f'weighting 应为 "vw" 或 "ew"，收到 {weighting!r}')
    title_text = FF6_TITLES[weighting]

    path = Path(path)
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    title = next((i for i, line in enumerate(lines) if title_text in line), None)
    if title is None:
        raise ValueError(f"找不到标题行：{title_text}")

    header = [c.strip() for c in lines[title + 1].split(",")]
    if header[1:] != raw_cols:
        raise ValueError(f"列名不符：{header[1:]}")

    rows = []
    for line in lines[title + 2:]:
        if not line.strip():
            break
        rows.append([c.strip() for c in line.split(",")])

    df = pd.DataFrame(rows, columns=["date"] + FF6_COLS)
    if not df["date"].str.fullmatch(r"\d{6}").all():
        raise ValueError("存在非 YYYYMM 格式的日期行")

    for col in FF6_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    if df[FF6_COLS].isna().any().any():
        raise ValueError("存在缺失值或无法解析的数值")
    if (df[FF6_COLS] <= -99.99).any().any():
        raise ValueError("存在 -99.99 或 -999 缺失代码")

    df.index = pd.to_datetime(df["date"], format="%Y%m").dt.to_period("M")
    df.index.name = "date"
    return df[FF6_COLS] / 100


FF_MOM6_RAW = ["SMALL LoPRIOR", "ME1 PRIOR2", "SMALL HiPRIOR",
               "BIG LoPRIOR", "ME2 PRIOR2", "BIG HiPRIOR"]


def load_ff_mom(path):
    """
    读取 Ken French 动量因子 CSV（F-F_Momentum_Factor.csv）的月度部分

    参数
    ----
    path: CSV 文件路径

    返回
    ----
    Series：名为 UMD，索引为月度 PeriodIndex（名为 date），单位为小数

    处理
    ----
    定位第一个以 ",Mom" 开头的表头行（第 4 行说明文字以 "Mom" 开头但无逗号，不会误认）；
    read_csv 读入其后全部内容，只保留日期为 6 位 YYYYMM 的月度行，
    即去掉年度表（4 位年份）和文字行

    异常
    ----
    找不到表头行、出现缺失值或 -99.99 / -999 缺失代码时抛出 ValueError
    """
    path = Path(path)
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    start = next((i for i, line in enumerate(lines)
                  if line.replace(" ", "").startswith(",Mom")), None)
    if start is None:
        raise ValueError("找不到以 ',Mom' 开头的表头行")

    df = pd.read_csv(path, skiprows=start)
    df.columns = [str(c).strip() for c in df.columns]
    df = df.rename(columns={df.columns[0]: "date"})

    df["date"] = df["date"].astype(str).str.strip()
    df = df[df["date"].str.fullmatch(r"\d{6}")].copy()

    df["Mom"] = pd.to_numeric(df["Mom"], errors="coerce")
    if df["Mom"].isna().any():
        raise ValueError("存在缺失值或无法解析的数值")
    if (df["Mom"] <= -99.99).any():
        raise ValueError("存在 -99.99 或 -999 缺失代码")

    s = df["Mom"] / 100
    s.index = pd.to_datetime(df["date"], format="%Y%m").dt.to_period("M")
    s.index.name = "date"
    return s.rename("UMD")
