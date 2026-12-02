# 第 15 天笔记

- **日期：** 2026-12-01 至 2026-12-02
- **主题：** 样本筛选的信息集原则；CRSP 月度面板清洗（去重、退市收益、t−1 筛选）
- **与 Day 14 的关系：** Day 14 初查发现问题（T2 重复、T4 按 t 月筛选删掉退市月、T6 退市收益），本日逐一制定规则并验证（Q23、Q24、Q25）

## 完成情况

### 推导
- t 月属性筛选 vs t−1 月属性筛选：$\mathbf 1\{i\in S_{t-1}\}\in\mathcal F_{t-1}$；$\mathbf 1\{i\in S_t\}$ 与 $R_{i,t}$ 同时决定且相关，按 $t$ 月筛选等于按结果选样本
- 最初把问题说成"根据当期可选股票配置"，已更正为：$S_t$ 在第 $t$ 月内才决定，且与 $R_{i,t}$ 相关
- 经济含义：并购退市时 $\bar R_D>\bar R_S$，偏差为负；业绩退市集中于小盘股 → 小盘一侧被高估 → SMB 被高估（SMB = 小减大，最初写反）；市场组合受影响小是因为 $w_D$ 小，而非"资产多"
- 复习 Day 14 式 (4) 的完整推导与数值自检（两只股票 ±10%，偏差 1%）；$R$ 含股利、$R^x$ 不含股利

### 代码
- `notebooks/day15_crsp_clean.ipynb`（Restart → Run All 通过；验收数字均写成 assert）
  - Q23 去重：整行重复删 53,674 行（`keep=False` 口径 98,661 行，44,987 组）；剩 3,259 组全为 A/D、全在最后一个月、两行 MthRet 相同且为 DE → 删 D 留 A，标记 `split_delist`；剩 4,890,926 行
  - Q25 退市收益：退出 29,283 只，最后一行 DE 28,821 只；非 DE 462 只保留原值，其中 NT 16 只收益缺失、未补值
  - Q24 t−1 筛选：月份缺口 0；8 个条件改用 `_lag` 列并加 $ME_{t-1}>0$，剩 3,490,755 行；TradingStatusFlg 条件删掉的退市月为 0，股票池内退市月保留 99.94%
  - 存盘：`data/processed/crsp_monthly_clean.parquet`（全部行 + `in_universe`）
- `notebooks/day14_crsp_load.ipynb` 整理为只含 T1–T6（原输出保留）
- 补充检查（Claude 在云端只读运行）：清洗后 D 行 25,769 行，全部是该股票的最后一行，0 例 D 之后再出现；2025-12 的 DE 行与 D 行均为 71

### 自检
- 第 1、3 题正确；第 2 题漏了"重复全在退市月"这一前提（检验：`is_last` 3,259 / 3,259），收益相同的检验为 `nunique` = 0

## 当天主线公式

$$
R_{p,t}=\sum_{i\in S_{t-1}} w_{i,t-1}R_{i,t} \tag{6}
$$

$$
E\!\left[R_{i,t}\mid i\in S_t\right]\neq E\!\left[R_{i,t}\mid \mathcal F_{t-1}\right] \tag{8}
$$

$$
\frac{22{,}216}{22{,}216+13}\approx 99.94\% \qquad \text{股票池内退市月的保留率}
$$

## 遗留问题
（编号对应 `notes/progress_log.md` 遗留问题总表）
1. 推迟至模块 3：Q1、Q13、Q20
2. 可选：Q15
3. 本日关闭：Q23、Q24、Q25、Q27
4. 仍未解决：Q26 代码对照表（MthRetFlg 已查到；其余见 `notes/crsp_codes.md` 草稿，待核实）

## 笔记提醒
- 8 个筛选条件合起来 = "美国注册公司在 NYSE/AMEX/Nasdaq 上市的普通股"；具体代码查 `notes/crsp_codes.md`
- `duplicated(keep=False)` 计组内全部行；`drop_duplicates()` 删的是每组除首行外的行，两者相差组数
- 合并（一对多）会增加行数：CRSP 查询结果的重复来自证券信息表按有效期存放（推测，待核实）
- `shift(1)` 取的是上一行，不一定是上个月；先检查月份缺口
- 布尔序列放在方括号里是选行，不能用 0/1 代替
- notebook 的变量取决于运行顺序；关键前提写成 assert
- 判断退市以 TradingStatusFlg = D 为准；"最后一行早于 2025-12"会漏掉 2025-12 退市的 71 只
- 删除任何东西之前先问：被删的部分里有没有以后要用的信息

## 第 16 天预告
核实并补全 `notes/crsp_codes.md`（Q26）；进入阶段 2：Compustat 账面价值与 CRSP–Compustat 链接表。
