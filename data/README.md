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

## Ken French 6 组合：规模 × B/M（2×3，月度）

| 项目 | 内容 |
|---|---|
| 文件名 | `data/raw/6_Portfolios_2x3.csv`（由 `6_Portfolios_2x3_CSV.zip` 解压，未改名） |
| 来源 | Kenneth R. French Data Library，6 Portfolios Formed on Size and Book-to-Market (2 x 3)（CSV） |
| 网址 | https://mba.tuck.dartmouth.edu/pages/faculty/ken.French/ftp/6_Portfolios_2x3_CSV.zip ；说明页 https://mba.tuck.dartmouth.edu/pages/faculty/ken.French/Data_Library/six_portfolios.html |
| 下载日期 | 2026-12-11 |
| 查询条件 | 无（直接下载 CSV） |
| 版本 | 文件头注明由 202610 CRSP 数据库生成（三因子文件为 202609，两者相差一期） |
| 结构 | 一个文件含多张表，每张表前有一行标题、一行列名：月度 VW 收益（第 15 行标题，第 17–1220 行数据）、月度 EW 收益、年度 VW、年度 EW、公司数、平均市值、VW 平均 BE/ME（两种分母）、OP、投资 |
| 列名 | SMALL LoBM、ME1 BM2、SMALL HiBM、BIG LoBM、ME2 BM2、BIG HiBM，对应 SL、SN、SH、BL、BN、BH |
| 单位 | 百分数（读取后除以 100）；缺失记为 −99.99 或 −999 |
| 月度样本期 | 1926-07 至 2026-10，共 1,204 个月；月度 VW 收益无缺失代码 |
| 口径说明 | 6 月末分组；BE/ME = 上一日历年最后一个财年末的 BE ÷ 上年 12 月 ME；断点与组合均包含公用事业与金融业 |
| 使用 | Day 21（HML 排查，Q35） |

## Ken French 动量因子 Mom（月度）

| 项目 | 内容 |
|---|---|
| 文件名 | `data/raw/F-F_Momentum_Factor.csv`（由 `F-F_Momentum_Factor_CSV.zip` 解压，未改名） |
| 来源 | Kenneth R. French Data Library，Momentum Factor (Mom)（CSV） |
| 网址 | https://mba.tuck.dartmouth.edu/pages/faculty/ken.French/ftp/F-F_Momentum_Factor_CSV.zip ；说明页 https://mba.tuck.dartmouth.edu/pages/faculty/ken.French/Data_Library/det_mom_factor.html |
| 下载日期 | 2026-12-13 |
| 查询条件 | 无（直接下载 CSV） |
| 版本 | 文件头注明由 202610 CRSP 数据库生成 |
| 结构 | 前 12 行为说明；第 14 行为列名 `,Mom`；第 15–1212 行为月度数据；之后为年度表（标题 "Annual Factors:"） |
| 列名 | Mom（即 UMD） |
| 单位 | 百分数（读取后除以 100）；缺失记为 −99.99 或 −999 |
| 月度样本期 | 1927-01 至 2026-10，共 1,198 个月；无缺失代码 |
| 口径说明 | 每月形成；规模断点为上月末 NYSE 市值中位数；prior 收益为 −12 至 −2 月，断点为 NYSE 第 30/70 分位；Mom = ½(SH+BH) − ½(SL+BL)；含 NYSE、AMEX、NASDAQ |
| 使用 | Day 23（UMD 与 French 核对） |

## Ken French 6 组合：规模 × 动量（2×3，月度）

| 项目 | 内容 |
|---|---|
| 文件名 | `data/raw/6_Portfolios_ME_Prior_12_2.csv`（由 `6_Portfolios_ME_Prior_12_2_CSV.zip` 解压，未改名） |
| 来源 | Kenneth R. French Data Library，6 Portfolios Formed on Size and Momentum (2 x 3)（CSV） |
| 网址 | https://mba.tuck.dartmouth.edu/pages/faculty/ken.French/ftp/6_Portfolios_ME_Prior_12_2_CSV.zip |
| 下载日期 | 2026-12-13 |
| 查询条件 | 无（直接下载 CSV） |
| 版本 | 文件头注明由 202610 CRSP 数据库生成 |
| 结构 | 一个文件含多张表，每张表前有一行标题、一行列名：月度 VW 收益（第 11 行标题，第 13–1210 行数据）、月度 EW 收益、年度 VW、年度 EW、公司数、平均市值、EW / VW 平均 prior 收益 |
| 列名 | SMALL LoPRIOR、ME1 PRIOR2、SMALL HiPRIOR、BIG LoPRIOR、ME2 PRIOR2、BIG HiPRIOR，对应 SL、SN、SH、BL、BN、BH（L/H 指 prior 收益低/高） |
| 单位 | 百分数（读取后除以 100）；缺失记为 −99.99 或 −999 |
| 月度样本期 | 1927-01 至 2026-10，共 1,198 个月；月度 VW 收益无缺失代码 |
| 口径说明 | 每月形成；ME 为上月末市值；PRIOR_RET 为 −12 至 −2 月 |
| 使用 | Day 23（UMD 不达标时逐格排查） |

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

## CRSP 月度个股（CIZ，Version 2）

| 项目 | 内容 |
|---|---|
| 文件名 | `data/raw/crsp_msf_ciz_1960_2025.zip`（67.6 MB；zip 内为单个 csv，pandas 可直接读取） |
| 来源 | WRDS → CRSP → Annual Update → Stock - Version 2 (CIZ) → Monthly Stock File |
| WRDS 表 | `crspa.wrds_msfv2_query`；查询编号 11960225 |
| 下载日期 | 2026-11-27 |
| 查询条件 | MthCalDt 1960-01-01 至 2025-12-31；Search the entire database；无条件筛选；输出 csv、zip 压缩、日期格式 YYYY-MM-DD |
| 字段 | 选中 18 个：PERMNO、PERMCO、MthCalDt、MthRet、MthRetx、MthRetFlg、MthPrc、MthPrcFlg、ShrOut、ShareType、SecurityType、SecuritySubType、USIncFlg、IssuerType、PrimaryExch、ConditionalType、TradingStatusFlg、SICCD；WRDS 自动附带 2 个：HdrCUSIP、Ticker |
| 规模 | 4,947,859 行 × 20 列（与 WRDS Result Count 一致） |
| 样本期 | 1960-01 至 2025-12，共 792 个月（年度更新，最新只到上一年 12 月） |
| 日期 | MthCalDt 为文本 YYYY-MM-DD，读取后转为月度 Period（列 `month`） |
| 单位 | MthRet、MthRetx：小数（最小值 −1）；ShrOut：千股；市值 \|MthPrc\| × ShrOut：千美元（Apple 2025-12 约 4.017e9 千美元） |
| 退市收益 | 已并入退市当月的 MthRet，标记 MthRetFlg = DE；样本期内退出的 29,283 只股票中，最后一行 28,821 只为 DE。CRSP 不对缺失的退市收益补值 |
| 已知问题 | ① (PERMNO, month) 重复 105,125 行，其中 98,661 行整行重复；约 3,259 组仅描述信息不同（收益、价格、股数相同）。② TradingStatusFlg = D 共 32,317 行，几乎都是退出股票的最后一行；按当月属性筛选普通股会删掉退市月。处理规则见下节 |
| 读取 | `notebooks/day14_crsp_load.ipynb`（初查）；`notebooks/day15_crsp_clean.ipynb`（清洗）；暂未写成 `src/ap/` 函数 |
| 使用 | Day 14（模块 2 数据初查）；Day 15（清洗，生成下节面板） |

## CRSP 月度清洗面板（处理后数据）

| 项目 | 内容 |
|---|---|
| 文件名 | `data/processed/crsp_monthly_clean.parquet`（约 140 MB） |
| 生成方式 | `notebooks/day15_crsp_clean.ipynb` 从上节原始文件生成（Restart → Run All 可重现）；生成日期 2026-12-02 |
| 规模 | 4,890,926 行，(PERMNO, month) 唯一；`in_universe` 为 True 的 3,490,755 行 |
| 去重 | ① 删整行重复 53,674 行；② 退市月的 A/D 两行（3,259 组）删 D 留 A，`split_delist` = True。依据：全在最后一个月，两行 MthRet 相同且为 DE |
| 股票池 | `in_universe`：8 个属性条件全部用 t−1 月的值（`_lag` 列），并要求 `me_lag` > 0；条件见 `notes/crsp_codes.md` |
| 退市收益 | 不补值。退出股票中非 DE 462 只保留原值，NT 16 只收益缺失；股票池内退市月保留 99.94% |
| 新增列 | `month`（月度 Period）；`me`（千美元）；8 个属性与 `me` 的 `_lag` 列；`month_lag`；`split_delist`；`in_universe` |
| 注意 | 判断退市以 TradingStatusFlg = D 为准；2025-12 退市 71 只，最后一行也在 2025-12 |
| 读取 | `pd.read_parquet("../data/processed/crsp_monthly_clean.parquet")`（需要 pyarrow） |

## Compustat 年度基本面

| 项目 | 内容 |
|---|---|
| 文件名 | `data/raw/comp_funda_1959_2025.zip`（zip 内为单个 csv） |
| 来源 | WRDS → Compustat - Capital IQ → Compustat → North America - Daily → Fundamentals Annual |
| 下载日期 | 2026-12-04 |
| 查询条件 | datadate 1959-01 至 2025-12；Consolidation = C；Industry Format = INDL（取消默认的 FS）；Data Format = STD；Currency = USD、CAD；Company Status = A、I；全库，无条件语句 |
| 变量 | gvkey, datadate, fyear, seq, ceq, pstk, pstkrv, pstkl, txditc, at, lt（WRDS 另附 costat, curcd, datafmt, indfmt, consol, tic） |
| 规模 | 591,316 行；datadate 1959–2025 |
| 依据 | WRDS 研究应用 "Fama-French Factors (Python)" 的查询条件；BE 定义见 Ken French 网站 Variable Definitions |
| 注意 | gvkey 须按字符串读取（前导零）；文件无 popsrc 列 |

## CRSP/Compustat Merged 链接表

| 项目 | 内容 |
|---|---|
| 文件名 | `data/raw/ccm_linktable.zip`（zip 内为单个 csv） |
| 来源 | WRDS → CRSP → Annual Update → CRSP/Compustat Merged → Compustat CRSP Link |
| 下载日期 | 2026-12-04 |
| 查询条件 | 全库；Link Types 全选（LC, LU, LS, LX, LD, LN, NR, NU）；Link primary 全选；不筛选，规则在本地实现 |
| 变量 | gvkey, tic, LINKPRIM, LIID, LINKTYPE, LPERMNO, LPERMCO, LINKDT, LINKENDDT（列名为大写） |
| 规模 | 110,130 行 |
| 注意 | LINKENDDT 有 20,369 个取值为 "E"（推断为仍有效，待对照 CCM 文档核实）；N 开头的链接类型 LPERMNO 为空 |
