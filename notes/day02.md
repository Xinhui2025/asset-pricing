# 第 2 天笔记

- **日期：** 2026-11-10
- **主题：** 模块 1，SDF 与期望收益–beta 表示

## 完成情况

**推导**
- E(R^i) − R^f = −β_{i,m} λ_m（本人约定 λ_m = var(m)/E(m) > 0；Cochrane 约定把负号并入 λ_m）；λ_m 只含 m 的矩，对所有资产相同
- 线性 SDF m = a + b'f 得因子 beta 模型，λ = −R^f var(f) b
- 单因子消费增长：b < 0（边际效用递减），λ > 0
- (1.16)：幂效用一阶展开 b = −βγ，近似 R^f β ≈ 1，得 λ_Δc ≈ γ var(Δc)（近似；Δc 取增长率为本人推断，以原文为准）

**阅读**
- Cochrane (2005) 第 1 章 Expected Return-Beta Representation；Mean-Variance Frontier 暂缓

**代码**
- price_return 迁入 src/ap/sdf.py（含校验、docstring，返回 price、rf、risk_premium、Er、R），pip install -e . 可导入；.gitignore 增加 *.egg-info/
- day02_beta_rep.ipynb：三状态经济，两资产 β 与风险溢价同号（资产 1 为负、资产 2 为正），E(R^i) − R^f = β_i λ 经 allclose 验证，λ 对两资产相等；f 缩放 10 倍时 β 与 λ 尺度互补、乘积不变
- 遗留 1：HAC 的 L 过小偏差、过大方差；月度超额收益自相关弱，故 t 值对 L 不敏感
- 遗留 2：use_correction 须放在 cov_kwds 内，默认 False，T=1203 时 t 值 4.4017 → 4.3999（约 0.04%）
- 教训：参数放错位置不报错，结果静默相同；"改参数结果不变"时先怀疑参数没生效

## 自检
- 未记录

## 当天主线公式
（据当日笔记整理，未逐式对照教材原文）

$$
E(R^i) - R^f = -\beta_{i,m}\lambda_m,\qquad \beta_{i,m} = \frac{\mathrm{cov}(m,R^i)}{\mathrm{var}(m)},\qquad \lambda_m = \frac{\mathrm{var}(m)}{E(m)} \tag{1}
$$

$$
m = a + b'f \;\Rightarrow\; E(R^i) - R^f = \beta_i'\lambda,\qquad \lambda = -R^f\,\mathrm{var}(f)\,b \tag{2}
$$

（$f$、$b$、$\beta_i$ 为 $K\times 1$，$\mathrm{var}(f)$ 为 $K\times K$；$\lambda_m$ 按本人符号约定）

$$
\lambda_{\Delta c} \approx \gamma\,\mathrm{var}(\Delta c) \tag{3}
$$

## 遗留问题

1. Newey–West 滞后阶数经验公式，待核对 Newey–West (1994) 原文
2. Δc 的确切定义，待核对原文
3. Mean-Variance Frontier（Cochrane 第 1 章余下部分），按计划后续安排
4. 为 price_return 补 tests/test_sdf.py（直接法与协方差公式一致）
5. 笔记中将 λ 的两种符号约定写清，避免混用

## 笔记提醒
- $\lambda$ 的两种符号约定：本人 $\lambda_m = \mathrm{var}(m)/E(m) > 0$ 配负号；Cochrane 把负号并入 $\lambda$
- statsmodels 的 `use_correction` 须放在 `cov_kwds` 内；放错位置不报错、结果静默不变

## 第 3 天预告

Cochrane 第 1 章余下部分，均值–方差前沿与 SDF 的关系（|E(R^i) − R^f| ≤ σ(m)/E(m) · σ(R^i)）；代码：补 test_sdf.py，并用 Ken French 市场超额收益的夏普比率与 HJ 型下界作初步对照。