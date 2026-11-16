# 第 5 天笔记（2026-11-16）

## 主题
模块 1：多资产 HJ 边界与最小方差 SDF

## 推导
- 多资产定价条件：E[mR^e]=0 ⇒ cov(R^e,m) = −E(m)μ
- SDF 投影：m = q + b′(R^e−μ) + ε，cov(R^e,ε)=0，q=E(m)
- Σb = −qμ ⇒ b = −qΣ⁻¹μ
- Var(m) = q²μ′Σ⁻¹μ + Var(ε)，最小方差对应 ε=0
- 最小方差 SDF：m_min = q[1−μ′Σ⁻¹(R^e−μ)]
- Var(m_min) = q²μ′Σ⁻¹μ
- 多资产 HJ 下界：σ(m)/E(m) ≥ √(μ′Σ⁻¹μ) = SR_max
- 最优组合权重：w ∝ Σ⁻¹μ
- 增加测试资产不会降低最大 Sharpe Ratio，因此 HJ 下界不会下降
- 最小方差 SDF 未施加正性约束，不一定满足 m>0

## 代码
- 使用 Ken French 月度三因子数据：Mkt-RF、SMB、HML；192607–202609，共 1203 个月
- 协方差矩阵采用分母 T，特征值均为正
- 月度最大 Sharpe Ratio：0.14924
- q=1，最小方差 SDF：均值 1，标准差 0.14924
- 三个资产的定价误差均接近 0（约 10⁻¹⁸）
- σ(m_min)/E(m_min) = SR_max，验证 HJ 下界等号关系
- SDF 最小值 −0.4954，最大值 1.7816；存在负值，不满足正性条件

## 经验与教训
- Pandas 负责数据处理，NumPy 负责矩阵运算
- `@`：矩阵乘法或向量内积；`*`：逐元素乘法，可触发广播
- 一维数组 `(N,)` 不区分行向量和列向量；运算前先检查 shape
- 使用 `np.linalg.solve()` 求解线性方程，避免显式求逆

## 遗留问题
1. 正性约束下的 SDF 存在性与构造
2. 测试资产集合对 HJ 距离的影响
3. CRRA 消费 CAPM 的 HJ 距离实证复现

## 第 6 天预告
按模块 1 继续推进 HJ 距离与消费 CAPM 的实证分析。

## 参考文献
- Cochrane (2005)，第 1 章 Mean-Variance Frontier
- Hansen & Jagannathan (1991)，Implications of Security Market Data for Models of Dynamic Economies
