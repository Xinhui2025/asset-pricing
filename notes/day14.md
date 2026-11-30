# 第 14 天笔记

- **日期：** 2026-11-26 至 2026-11-30
- **主题：** 模块 2 开始：退市偏差与价值加权的权重口径；CRSP CIZ 月度数据下载与初查

## 完成情况

### 推导
- 退市偏差（等权）：剔除退市股票后 $R_p^{\text{drop}}=\bar R_S$，偏差为 $\frac{k}{N}(\bar R_S-\bar R_D)$；退市多因业绩差，偏差为正
- 最初把 $R_p^{\text{drop}}$ 的分母写成 $N$（应为 $N-k$）；该式恰好对应"缺失值填 0"的偏差 $-\frac{k}{N}\bar R_D$
- 价值加权：偏差中的 $k/N$ 换为退市股票的市值占比 $w_D$，远小于 $k/N$
- 规模溢价：不处理退市收益 → 小盘组合被高估 → SMB 被高估（最初方向读反，已更正）
- 价值加权用 $ME_{t-1}$：改用 $ME_t$ 的偏差为 $\operatorname{cov}_w(R^x,R)/(1+R_p^x)$，近似为横截面方差，恒为正
- $R$ 含股利，用于组合收益；$R^x$ 不含股利，用于更新市值与权重
- 依据：WRDS CIZ 讲座材料（2025-05）、WRDS CIZ 变更公告；Shumway (1997) 的 −30% 补值仅通过文献转述得知，未见原文

### 代码
- WRDS 下载：`crspa.wrds_msfv2_query`，查询编号 11960225，1960-01 至 2025-12，4,947,859 行 × 20 列
- `notebooks/day14_crsp_load.ipynb`：
  - T1 日期转为月度 Period：792 个月，通过
  - T2 (PERMNO, month) 重复：105,125 行；整行重复 98,661 行；约 3,259 组仅描述信息不同，收益、价格、股数相同
  - T3 MthRet：小数口径（最小值 −1，均值 0.0096）；缺失 82,146 行（含重复行）
  - T4 筛选漏斗：8 个条件后剩 3,529,559 行；只用 TradingStatusFlg == A 删掉 100,088 行
  - T5 ShrOut 为千股，市值单位为千美元（Apple 2025-12 约 4.017e9 千美元）
  - T6 样本期内退出 29,283 只：最后一行 MthRet 缺失比例 0.0005；MthRetFlg = DE 占 28,821 只；TradingStatusFlg = D 占 28,957 只

### 自检
- 3 题全部正确：偏差 2.05%；VW 偏差由 $w_D$ 决定；dropna 与填 0 均为正偏差

## 当天主线公式

$$
R_p^{\text{drop}}-R_p^{\text{true}}=\frac{k}{N}\big(\bar R_S-\bar R_D\big) \tag{1}
$$

$$
R_p^{\text{drop}}-R_p^{\text{true}}=w_D\big(\bar R_S-\bar R_D\big),\qquad w_D=\frac{\sum_{i\in D}ME_i}{\sum_{i}ME_i} \tag{2}
$$

$$
R_{p,t}=\sum_i w_{i,t-1}R_{i,t},\qquad w_{i,t-1}=\frac{ME_{i,t-1}}{\sum_j ME_{j,t-1}} \tag{3}
$$

$$
\sum_i w_{i,t}R_{i,t}-\sum_i w_{i,t-1}R_{i,t}=\frac{\operatorname{cov}_w(R^x,R)}{1+R_p^x} \tag{4}
$$

## 遗留问题
（编号对应 `notes/progress_log.md` 遗留问题总表）
1. 推迟至模块 3：Q1、Q13、Q20
2. 可选：Q15
3. 新增：Q23 去重规则；Q24 普通股筛选改用 $t-1$ 属性；Q25 退市收益核对与 Shumway 补值；Q26 代码对照表

## 笔记提醒
- 判断收益口径看下界：小数口径最小值为 −1，百分数口径为 −100
- `crsp.dtypes` 输出末行的 `dtype: object` 是该 Series 本身的类型，与各列无关；pandas 3.x 文本列显示为 `str`
- `duplicated(keep=False)` 标出重复组的全部行；`nunique` 在组内计数，`.gt(1).sum()` 跨组计数
- CIZ 的 MthCalDt 是月末交易日，不一定是自然月最后一天；与 FF、FRED 合并前统一转为月度 Period
- 筛选条件不能凭记忆直接使用：TradingStatusFlg == A 会删掉约 99% 的退市月
- 有收益值不等于含退市收益，要看 MthRetFlg 是否为 DE

## 第 15 天预告
确定清洗规则：去重（Q23）；以 $t-1$ 月属性筛选普通股（Q24）；用 Delisting Information 表核对退市收益（Q25）；生成清洗后的月度面板。
