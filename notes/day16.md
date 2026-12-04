# 第 16 天笔记

- **日期：** 2026-12-02 至 2026-12-04
- **主题：** 会计数据的时点约定（FF 1992）；BE 与 B/M 的定义；下载 Compustat 与 CCM 链接表；链接表筛选
- **与 Day 15 的关系：** Day 15 的信息集原则（筛选变量 ∈ 筛选日信息集）用到会计数据上，即 6 月分组规则；CRSP（PERMNO）与 Compustat（GVKEY）编号不同，用链接表对接

## 完成情况

### 推导
- 主线：HML = 高 B/M 组 − 低 B/M 组；CRSP 有收益与 ME、无 BE，Compustat 有 BE、无收益，链接表负责对接两边的公司
- BE、ME、B/M 的定义：Ken French 网站 Variable Definitions
- 时点约定（FF 1992, §I.A, pp. 429–430）：t−1 年内结束的财年会计数据，与 t 年 7 月至 t+1 年 6 月的收益配对；至少 6 个月间隔，作者称"保守"；Basu (1983) 假设 3 个月；10-K 须在 90 天内提交，但并非全部遵守（不遵守比例 19.8% 为工具转述，待对照 p. 429 核实）
- B/M 分母用 t−1 年 12 月末 ME；规模用 t 年 6 月末 ME
- 更正：Claude 最初用"盈利超预期"解释 1 月分组的偏差方向，属原文之外的推理，已撤回；偏差方向留待构造 HML 后实证检验（3 月 vs 6 月分组）

### 代码
- 下载：`comp_funda_1959_2025.zip`（591,316 行）、`ccm_linktable.zip`（110,130 行，全部 linktype、linkprim）；`data/README.md` 已记录
- `notebooks/day16_ccm_link.ipynb`
  - Compustat：gvkey 按字符串读入（长度全为 6）；indfmt / datafmt / consol 全为 INDL / STD / C
  - 链接表：列名转小写；linkenddt 的 "E"（20,369 个）按 WRDS 代码替换为当天日期；linkdt、linkenddt 保留到日（链接起止常在月中，有效性按日判断）
  - 筛选：linktype ∈ {LC, LU, LS, LN} 且 linkprim ∈ {P, C}，得 39,436 行（LC 16,483；LU 15,826；LS 6,942；LN 185）
  - 同一 PERMNO 的链接区间重叠 0；linkdt ≤ linkenddt 全部成立
  - 存盘：`data/processed/ccm_link_clean.parquet`
- 规则修正：最初采用 WRDS 代码的"L 开头 + P/C"（39,645 行），检查发现 93 处 PERMNO 重叠（86 个 PERMNO）：89 处涉及 LD，4 处涉及 LX；WRDS 代码合并后无去重。按 CRSP 官方定义排除软链接 LD、LX 后重叠为 0
- LX 重叠的来源：4 处 LX 的 liid 均为 01C，同期该 PERMNO 另有一条 liid = 01 的 LC/LU 链接；即同一只 CRSP 股票，被正常发行与在外国交易的发行同时指向

### 自检
- 第 1 题正确（补充：10-K 90 天期限未必遵守，对晚交公司 $BE_{i,t-1}\notin\mathcal F_{t.03}$）
- 第 2 题方向对，理由应为"链接起止在月中，有效性按日判断"；转成月份会把已失效链接判为有效，并凭空制造重叠
- 第 3 题未答出，已补充（LD = 重复，另有更好链接；LX = 链接到外国交易所交易的发行；二者为软链接，是 93 处重叠的全部来源）

## 当天主线公式

$$
BE_{i,t-1}\in\mathcal F_{t.06} \qquad \text{（6 月末分组时，上一财年 BE 已公开）}
$$

$$
BE = SE + \texttt{txditc} - PS
$$

$$
(B/M)_{i,t}=\frac{BE_{i,t-1}}{ME_{i,\,\text{Dec}\,t-1}}
$$

$$
\texttt{linkdt}\le \text{日期} \le \texttt{linkenddt} \qquad \text{（链接有效）}
$$

## 遗留问题
（编号对应 `notes/progress_log.md` 遗留问题总表）
1. 推迟至模块 3：Q1、Q13、Q20
2. 可选：Q15
3. 本日关闭：Q26（不专门整理，遇到再查）
4. 新增：Q28 CCM 代码含义待核实（LINKENDDT 的 "E"，指南只定义了 99999999；liid 的 "C" 后缀）；Q29 Compustat 文件无 popsrc 列，North America 是否即 popsrc = D

## 笔记提醒
- 依据原则：讲解与任务以原文或前人成熟做法为准，标出处；原文未讨论的写"原文未讨论"
- 二手资料对 LC、LU 的解释有颠倒的，以 CRSP 官方指南为准：LC = 研究已完成；LU = 未经研究、按 CUSIP
- LINKTYPE 管"对应是否可靠"，LINKPRIM 管"是不是公司的主要股票"；N 开头 = 没有链接
- 链接表清洗目标：任何一天，一个 PERMNO 最多对应一个 GVKEY（不是"一一对应"）
- gvkey 必须按字符串读（前导零）
- 含 "E" 的列先替换再 `pd.to_datetime`；`errors="coerce"` 会静默变成 NaT
- `groupby(...).shift(1)`：只在组内取上一行
- 整数列不能存缺失值：先确认无缺失，再 `astype(int)`
- 复习 Day 15 时澄清：TradingStatusFlg（A/D，交易状态）与 MthRetFlg（DE 等，收益算法）是两列；"最后一个月"指该股票自己的最后一行，不是样本末；退出 29,283 只中 DE 占 98.4%，非 DE 462 只（含 NT 16 只）保留原值

## 第 17 天预告
用 Compustat 构造 BE：WRDS 代码口径（只用 seq）与 Ken French 口径（seq → ceq + pstk → at − lt）各算一遍；检查同一 GVKEY 同一日历年多条记录（WRDS 文字说明"取该年最后一条"，代码未实现）。
