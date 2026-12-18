# 实证资产定价复现 | Empirical Asset Pricing Replication

用 Python 从 CRSP 与 Compustat 原始数据出发，复现美股经典因子，并检验消费资本资产定价模型（消费 CAPM）。项目自 2026 年 11 月开始，持续更新。

## 主要结果

### 1. 因子复现：与 Ken French 官网数据核对

| 因子 | 样本期 | 月度相关系数 | 月均收益差（本项目 − French，百分点） |
|---|---|---|---|
| SMB（规模） | 1963-07 至 2025-12 | 0.995 | 0.02 |
| HML（价值） | 1963-07 至 2025-12 | 0.983 | −0.02 |
| UMD（动量） | 1961-02 至 2025-12 | 0.999 | 0.002 |

HML 尚未达到项目设定的 0.99 标准。逐组合、分年代比较显示，差异集中在两处：1960 年代六个组合普遍偏低，以及 1990–2009 年的大盘高 B/M 组合。具体原因仍在排查。

### 2. 消费 CAPM 的 Hansen–Jagannathan 距离

- 测试资产为 Fama–French 三因子与无风险资产，样本期为 2007-02 至 2026-08。
- 消费增长与收益的配对方式会改变结论：采用 $C_{t+1}/C_t$ 配对时，HJ 距离在风险厌恶系数约 10–15 处最低。
- 这一改善不稳健：删去 2020 年 3–6 月后，该低点消失。

## 方法要点

- **CRSP 清洗**：去除重复记录，保留退市收益；股票池按上月（$t-1$）属性筛选，避免按当月结果选样本。清洗后共 4,890,926 条股票月度记录。
- **账面市值比**：用 CCM 链接表匹配 Compustat 与 CRSP；每年 6 月末分组，使用上一年的账面权益与 12 月市值，避免前视偏差。
- **SMB、HML**：以 NYSE 断点做规模 × B/M 的 2×3 分组，计算市值加权收益。
- **UMD**：以 $t-12$ 至 $t-2$ 月的累计收益为信号，每月做规模 × 动量的 2×3 分组。
- **核对**：同时比较相关系数、波动尺度和平均收益差，因为相关系数无法发现单位错误或固定偏差。

## 代码导航

| 内容 | 位置 |
|---|---|
| CRSP 读入与清洗 | `notebooks/day14_crsp_load.ipynb`、`day15_crsp_clean.ipynb` |
| 链接表、账面权益与 B/M | `notebooks/day16_ccm_link.ipynb`、`day17_be.ipynb`、`day18_bm.ipynb` |
| SMB、HML 的构造与核对 | `notebooks/day19_ff_factors.ipynb`、`day20_ff_factors.ipynb`、`day21_hml_check.ipynb` |
| UMD 的构造与核对 | `notebooks/day22_umd.ipynb`、`day23_umd.ipynb`、`day24_umd_ew.ipynb` |
| 消费 CAPM | `notebooks/day06_hj_distance.ipynb`、`day11_ccapm_robustness.ipynb`、`day12_ccapm_robustness.ipynb` |
| 可复用函数与测试 | `src/ap/`、`tests/` |
| 推导与学习笔记 | `notes/` |

## 运行方式

```bash
conda env create -f environment.yml
conda activate ap
pip install -e .
```

仓库不包含原始数据。CRSP 与 Compustat 需通过 WRDS 授权获取，Ken French 与 FRED 数据可公开下载。来源、查询条件与文件名见 `data/README.md`。将文件放入 `data/raw/` 后，按编号顺序运行 notebook。

## 后续计划

Fama–MacBeth 回归、GRS 检验与 Shanken 修正。

## 说明

本项目在学习过程中使用 Claude 辅助讲解、审阅代码与排错，部分数据读取函数由 Claude 编写；因子构造与 HJ 距离等核心代码由本人编写。
