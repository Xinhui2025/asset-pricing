# 第 18 天笔记

- **日期：** 2026-12-05 至 2026-12-06
- **主题：** BE 接到 PERMNO（链接按分组日判断）；公司层 12 月 ME；B/M；CAD 删除；接不上 ME 的诊断
- **与 Day 15–17 的关系：** Day 15 清洗 CRSP（收益、股票池），Day 16 清洗链接表，Day 17 算 BE；本日把三者对上，得到每家公司每年的 B/M

## 完成情况

### 推导
- 主线：BE 在 Compustat（gvkey，公司），ME 与收益在 CRSP（PERMNO，股票）；链接表把 gvkey 对到股票编号
- 链接有效性按分组日 t 年 6 月末判断：6 月末分组并开始持有该股票一年，BE 应接到当天公司对应的股票。与"6 月末财报已公开"是两个问题：后者决定用哪一年的 BE（信息集），前者决定 BE 属于哪只股票（身份），只是日期重合
- 年中换 PERMNO：组合 7 月至次年 6 月不换成分股，新编号到下一个 6 月才进入，与新股同理，属于年度再平衡的设计后果，不需要修正
- 一家公司只出现一次（惯例）：链接表删去次要股票 J，每家公司只留主要股票提供收益；否则断点与等权组合会重复计算公司。两只都留、各用自己 ME 加权在 VW 下也可行
- ME 按 PERMCO 加总：分子 BE 是整家公司的，分母也要是公司总市值，被删去的次要股票市值也计入
- 只用主要股票的收益、却按公司总市值加权，误差 = w_C (r_A − r_C)；需各类股收益近似相同（现金流权利相同，只差投票权）或次要股票占比小
- 符号易混：股票类别"C 类股"与 linkprim 代码 "C"（CRSP 认定的主要股票）无关
- 币种不同不能相除：CAD 公司的 BE 为加元、ME 为美元

### 代码
- `notebooks/day17_be.ipynb` 末尾：BE 存盘为 `data/processed/comp_be.parquet`（589,995 行；gvkey 为长度 6 的字符串）
- `notebooks/day18_bm.ipynb`
  - 第 1 段：comp 与链接表按 gvkey 合并（inner，580,736 行），筛选 linkdt ≤ jdate ≤ linkenddt，得 377,206 行；gvkey 34,385 个、lpermno 35,006 个；未匹配 (gvkey, dyear) 212,789 个
  - 第 2 段：len(bm) − n_match = 0，每个 (gvkey, dyear) 只对应一只 PERMNO；反方向由 Day 16 D1 保证
  - 链接样本 Q30/Q31：CAD 5,629 行（1.5%，全样本约 12%）；be_kf > 0 为 301,423，≤ 0 为 14,427（3.8%），缺失 61,356
  - 第 3 段：12 月且 in_universe 的行按 (PERMCO, year) 加总 me，sum(min_count=1)，除以 1000 换成百万美元；288,312 行，无重复，≤ 0 为 0，缺失 80；Apple（PERMCO 7）2020 年为 2,232,279
  - 第 4 段：按 (lpermco, dyear) = (PERMCO, year) left 合并；接上 ME 259,268，未接上 117,938；B/M 只对 be_kf > 0 计算，245,271 行，中位数 0.64，四分位 0.34–1.08，最小 0.000008，最大 81.3
  - CAD：有 B/M 的 497 行全部 USIncFlg = Y，股票池排除不掉；按 curcd 删除全部 5,629 行，有 B/M 剩 244,774
  - 接不上 ME 的诊断：1959 年 100%（无 1959 年 CRSP 数据）；1972 年 39%（NASDAQ 首月无 t−1 属性）；1973 年后逐年上升至 2025 年 66%。1973 年后的缺失：12 月无记录 10,013；有记录但不在股票池 99,810（FUND 55,493、USIncFlg = N 27,031、REIT 8,241、ADR 等）；在股票池但 12 月 me 缺失 29（编号一致性已核对，不一致 0）
  - 存盘 `data/processed/bm_annual.parquet`：244,774 行；(gvkey, dyear)、(lpermno, dyear) 均无重复；bm 全为正

### 自检
- 第 1 题部分正确：结论对；链接日的理由应为"6 月末分组并开始持有"，不是信息可得
- 第 2 题正确（补充：分子分母须同在公司层面）
- 第 3 题正确（补充：第 1 段是 BE 配股票编号，第 4 段是 BE 配市值；第 1 段用 left 结果相同）

## 当天主线公式

$$
\texttt{linkdt} \le \texttt{jdate} \le \texttt{linkenddt}, \qquad \texttt{jdate} = (t-1)+1 \text{ 年 6 月 30 日}
$$

$$
ME^{\text{公司}}_{\text{Dec}\,t-1} = \frac{1}{1000}\sum_{\text{PERMNO} \in \text{PERMCO}} \texttt{MthPrc}\times\texttt{ShrOut}
$$

$$
(B/M)_{i,t} = \frac{BE_{i,t-1}}{ME^{\text{公司}}_{i,\text{Dec}\,t-1}}, \qquad BE_{i,t-1} > 0
$$

$$
r_A - r_{\text{公司}} = w_C\,(r_A - r_C)
$$

## 遗留问题
（编号对应 `notes/progress_log.md` 遗留问题总表）
1. 推迟至模块 3：Q1、Q13、Q20
2. 可选：Q15
3. 仍未解决：Q28、Q29、Q31（占比已统计；BE ≤ 0 不参与 HML 分组，待对照 FF 1993 核实）
4. 已解决：Q30（删除 CAD）
5. 新增：Q32 股票进入 CRSP 的首月因无 t−1 属性被排除出股票池（1972-12 NASDAQ；12 月首月 2,309 行），是否与 FF 一致，与 French 数据核对时检验

## 笔记提醒
- 链接日（身份）与信息集（可得）是两个问题，日期重合
- PERMNO = 股票（取收益、交易所等属性）；PERMCO、gvkey = 公司（加总 ME、取 BE）；comp 本身没有 PERMCO，lpermco 来自链接表
- "C 类股"与 linkprim "C" 无关
- me 单位为千美元（ShrOut 以千股计），BE 为百万美元，相除前 me / 1000
- groupby 后先选列 ["me"]；聚合结果另存为新表 + reset_index，不能直接赋值回原表（按索引对齐，静默填 NaN）
- sum 默认把全缺失加成 0，用 min_count=1
- 合并后要统计配不上的行时用 left；inner 会让它们消失
- read_parquet 没有 index 参数；assert 一列布尔值要先 .all() 或 .sum()
- 排查合并缺失：顺着来源逐关回查，先分类计数，再细看最大的一类
- 代码含义待核实：ShareType SB、UG；PrimaryExch R、B

## 第 19 天预告
t 年 6 月末分组：6 月公司层 ME（规模）；NYSE 断点（规模中位数，B/M 第 30、70 百分位）；2×3 组合；7 月至次年 6 月价值加权收益；构造 SMB、HML，与 Ken French 数据核对。
