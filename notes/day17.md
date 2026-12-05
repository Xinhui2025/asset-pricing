# 第 17 天笔记

- **日期：** 2026-12-04 至 2026-12-05
- **主题：** BE 的分层定义与经济含义；datadate 与 fyear；Compustat 检查与去重；两种口径计算 BE
- **与 Day 16 的关系：** Day 16 定了时点约定与 B/M 的分子分母；本日把分子 BE 从 Compustat 算出来，并确定"t−1 年"用 datadate 的年份

## 完成情况

### 推导
- BE 定义（Ken French 网站 Variable Definitions）：SE + txditc − PS；PS 依次取 pstkrv、pstkl、pstk；SE 依次取 seq、ceq + pstk、at − lt；细节见 Davis, Fama, and French (2000)（未见原文）
- 减 PS：ME 是普通股市值，分子也只能是普通股股东权益
- SE 第二层用 pstk、PS 首选 pstkrv：前者是复原 seq（须与 seq 记账口径一致，用账面值），后者是估计优先股实际求偿额
- 加回 txditc：加速折旧使前期少缴税、形成递延税负债；持续投资时负债滚动不还，更接近权益；停止投资时负债反转、需现金偿还，全额加回会高估 BE（标准解释，来自模型记忆；DFF 2000 未见原文）
- datadate = 财年结束日；fyear = Compustat 标的年份（1–5 月结束记上一年）。FF 规则看财年在哪年结束，用 datadate 年份；用 fyear 会使 1–5 月结束的公司提前一年使用，间隔仅 5 个月
- 负 BE：B/M 为负会破坏"B/M 越高、估值越低"的单调性；FF 断点只用正 BE，负 BE 单列 BE < 0 组合

### 代码
- `notebooks/day17_be.ipynb`
  - 读入 591,316 行 × 17 列；fyear 为 int64，无缺失
  - AAPL（9 月）、MSFT（6 月）、WMT（1 月）的 datadate 与 fyear 符合规则；fyear 规则全样本成立 100%
  - seq = ceq + pstk：三者非缺失 479,635 行，|差| < 0.01 的占 99.92%（约 381 行不成立，不影响 BE）
  - curcd：USD 520,431，CAD 70,885
  - (gvkey, datadate 年份) 有 2 条的 1,321 组，无 3 条以上；datadate 相同的 0 组，全部是改财年末所致；保留最晚一条，得 589,995 行，CECO 1992 保留 12-31（seq = −0.792）
  - 两种 BE：seq 缺失 110,470 行，其中 ceq + pstk 补 3,312、at − lt 补 6,444；be_wrds 非缺失 479,525（≤ 0：49,847），be_kf 非缺失 489,281（≤ 0：49,985）；seq 非缺失时两者差为 0
- WRDS 口径对照公开转载的 WRDS Python 代码（非官网原页）：PS 三者全缺记 0、txditc 缺失记 0、BE ≤ 0 设缺失、年份取 datadate 年份、未按年去重
- 去重写法修正：groupby(...).tail(1) 前必须 sort_values(["gvkey", "datadate"])

### 自检
- 第 1 题正确（补充：间隔仅 5 个月）
- 第 2 题正确
- 第 3 题正确（不报错，属静默失败）

## 当天主线公式

$$
BE = SE + \texttt{txditc} - PS
$$

$$
PS = \texttt{pstkrv} \to \texttt{pstkl} \to \texttt{pstk} \to 0
$$

$$
SE = \texttt{seq} \to \texttt{ceq} + \texttt{pstk} \to \texttt{at} - \texttt{lt}
$$

$$
t-1 = \text{year}(\texttt{datadate}) \qquad \text{（每个 gvkey、每年取 datadate 最晚一条）}
$$

## 遗留问题
（编号对应 `notes/progress_log.md` 遗留问题总表）
1. 推迟至模块 3：Q1、Q13、Q20
2. 可选：Q15
3. 仍未解决：Q28、Q29
4. 新增：Q30 CAD 记录的处理（合并链接表后，看能连到 CRSP 股票池的有多少）；Q31 BE ≤ 0 的处理（WRDS 设缺失 vs FF 单列 BE < 0 组合），在链接样本中的占比

## 笔记提醒
- "t−1 年"用 datadate 的年份，不用 fyear
- 浮点数不能用 == 0 比较，用 .abs() < 容差
- dropna 是 DataFrame 方法：comp.dropna(...)
- Jupyter 单元格只显示最后一行，多个结果用 print
- duplicated(keep=False) 标出所有重复行
- groupby(...).tail(1) 依赖当前顺序，先排序
- combine_first 链式回退；fillna(0) 放在最后
- 按 gvkey 筛选写字符串 "001050"，写成整数会返回空表
- 链式计算两列时，检查两列公式是否真的不同（be_kf 曾误用 seq）

## 第 18 天预告
用链接表把 Compustat BE 对接到 CRSP PERMNO（链接按日判断有效性）；在链接样本中检查 CAD 记录与 BE ≤ 0 的占比；把 BE 与 t−1 年 12 月 ME 配对，构造 B/M。
