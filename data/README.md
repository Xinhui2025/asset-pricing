# 数据说明

原始数据放在 `data/raw/`，处理后数据放在 `data/processed/`，两者均不入 Git（见 `.gitignore`）；本文件入 Git。WRDS 账号信息不写入仓库。

## Ken French 三因子（月度）

| 项目 | 内容 |
|---|---|
| 文件名 | `data/raw/F-F_Research_Data_Factors.csv` |
| 来源 | Kenneth R. French Data Library，Fama/French 3 Factors（CSV） |
| 网址 | https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html |
| 下载日期 | 2026-10-27 |
| 查询条件 | 无（直接下载 CSV） |
| 版本 | 文件头注明由 202609 CRSP 数据库生成 |
| RF 来源 | 文件头注明：1 个月国库券利率 202405 前取自 Ibbotson Associates，202406 起取自 ICE BofA US 1-Month Treasury Bill Index |
| 结构 | 先为月度表，其后为年度表；列为 Mkt-RF、SMB、HML、RF |
| 单位 | 百分数（读取后除以 100） |
| 月度样本期 | 1926-07 至 2026-09，共 1203 个月；无缺失、无 −99.99 |
| 读取 | `ap.data.load_ff3(path)`：自动定位表头、截去年度表、转为小数 |
| 使用 | Day 1、Day 3、Day 4、Day 5 |

## FRED 消费与人口（月度）

| 项目 | 内容 |
|---|---|
| 文件名 | `data/raw/PCENDC96.csv`、`data/raw/PCESC96.csv`、`data/raw/POPTHM.csv` |
| 来源 | FRED（Federal Reserve Bank of St. Louis），原始数据来自 U.S. Bureau of Economic Analysis，Personal Income and Outlays |
| 网址 | https://fred.stlouisfed.org/series/PCENDC96 ；https://fred.stlouisfed.org/series/PCESC96 ；https://fred.stlouisfed.org/series/POPTHM |
| 下载日期 | 2026-11-18 |
| 查询条件 | 无（各序列页面 Download → CSV，默认设置） |
| 序列 | `PCENDC96`：实际个人消费支出，非耐用品；`PCESC96`：实际个人消费支出，服务；`POPTHM`：人口（含海外驻军） |
| 单位 | `PCENDC96`、`PCESC96`：十亿链式 2017 美元，季调年率；`POPTHM`：千人，未季调 |
| 结构 | 两列：`observation_date`（月初日期，YYYY-MM-01）与序列 ID 同名的数值列 |
| 样本期 | `PCENDC96`、`PCESC96`：2007-01 至 2026-09，共 237 个月；`POPTHM`：1959-01 至 2026-09，共 813 个月；均无缺失 |
| 注意 | 链式美元的分项相加不严格可加；月度链式实际值只从 2007-01 开始 |
| 使用 | Day 6（CRRA 消费 CAPM 的 HJ 距离） |

## FRED 利率：期限利差（月度）

| 项目 | 内容 |
|---|---|
| 文件名 | `data/raw/GS10.csv`、`data/raw/TB3MS.csv` |
| 来源 | FRED（Federal Reserve Bank of St. Louis），原始数据来自 Board of Governors of the Federal Reserve System，H.15 Selected Interest Rates |
| 网址 | https://fred.stlouisfed.org/series/GS10 ；https://fred.stlouisfed.org/series/TB3MS |
| 下载日期 | 2026-11-18 |
| 查询条件 | 无（各序列页面 Download → CSV，默认设置） |
| 序列 | `GS10`：10 年期国债固定期限收益率；`TB3MS`：3 个月国库券二级市场利率 |
| 单位 | 年化百分数；月度值为月内平均 |
| 结构 | 两列：`observation_date`（月初日期，YYYY-MM-01）与序列 ID 同名的数值列 |
| 样本期 | `GS10`：1953-04 至 2026-10，共 883 个月；`TB3MS`：1934-01 至 2026-10，共 1114 个月；均无缺失 |
| 注意 | 月内平均值在月末才完全可知；作为工具变量 $z_t$ 时与第 $t+1$ 月收益配对 |
| 使用 | Day 7（期限利差 $z_t$ = GS10 − TB3MS，构造管理组合） |
