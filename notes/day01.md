# 第 1 天笔记

- **日期：** 2026-11-09
- **主题：** 模块 1，基本定价方程与 SDF

## 完成情况

**推导**
- 两期效用最大化得 m_{t+1} = β u′(c_{t+1}) / u′(c_t)，p_t = E_t[m_{t+1} x_{t+1}]
- E[mR] = 1；对超额收益 R^e = R^a − R^b，E[mR^e] = 0
- 协方差表达：R^f = 1/E[m]；E[R^i] − R^f = −R^f cov(m, R^i)
- 特质性风险不被定价：x = proj(x|m) + ε，只需 E[mε] = 0

**阅读**
- Cochrane (2005) 第 1 章，1.1 节至 1.4 节 Idiosyncratic Risk Does Not Affect Prices 为止

**代码 (a)：三状态经济**
- 函数 `price_return(pi, m, x)`，返回价格、无风险收益、风险溢价
- 直接法 E[x]/p − R^f 与协方差公式 −R^f cov(m, R) 一致（atol=1e-10）
- 测试数据下 E[R] > R^f，风险溢价为正（来源：cov(m, x) < 0）

**代码 (b)：Ken French 市场超额收益**
- 数据：月度 Mkt-RF，192607 至 202609，共 1203 个月，已截去年度表
- 均值 0.694%/月；OLS t = 4.54；HAC t（L=6）= 4.40
- 滞后阶数 L = 0, 3, 6, 12, 24 对应 HAC t：4.545, 4.388, 4.402, 4.245, 4.406
- 结论：均值显著为正，对滞后阶数不敏感

## 自检
- 未记录

## 当天主线公式
（据当日笔记整理，未逐式对照教材原文）

$$
p_t = E_t[m_{t+1}x_{t+1}],\qquad m_{t+1} = \beta\,\frac{u'(c_{t+1})}{u'(c_t)} \tag{1}
$$

$$
R^f = 1/E(m) \tag{2}
$$

$$
E(R^i) - R^f = -R^f\,\mathrm{cov}(m, R^i) \tag{3}
$$

## 遗留问题

1. 滞后阶数的选取规则（如 Newey–West 经验公式）未讨论
2. statsmodels HAC 的 `use_correction` 默认行为，待查文档
3. Expected Return-Beta Representation（Cochrane 1.4 之后），第 2 天内容
4. 函数仍在 notebook 中，择机搬到 `src`；确认 `data/raw/` 已加入 `.gitignore`

## 笔记提醒
- $R^f = 1/E(m)$ 为总收益（gross），不是净收益
- Ken French 数据单位为百分数，计算前除以 100

## 第 2 天预告

SDF 与 beta 表示的初步形式