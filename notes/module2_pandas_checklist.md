# 模块 2 过渡周：pandas 数据对齐检查清单

来源：Day 12 模块 1 结束检查（代码 A 组）。代码均摘自本人 Day 1–12 的 notebook。
原则：这些错误大多**不报错**，每一步都要有一个验收动作。

## A1 读数据，转为月度 PeriodIndex
```python
s.index = s.index.to_period("M")          # load_fred；load_ff3 同理
```
- 不同数据源对同一个月的日期标注不同：FF、FRED 为月初，**CRSP 为月末交易日**；统一转为 Period 再对齐
- 验收：`print(type(df.index))` 两边都是 PeriodIndex；合并后行数不为 0
- 坑：两边索引类型不同（Period 对 Timestamp，或月初对月末），内连接得到空表且不报错

## A2 单位
```python
return df[FF3_COLS] / 100                  # load_ff3：只在读数据时转换一次
```
- 下游一律不再转换；不要原地修改后重跑单元格（会重复变换）
- 验收：`abs().mean()`，月度股票收益小数口径约 0.03–0.05

## A3 合并
```python
df = ff.join(cg, how="inner")                                  # DataFrame.join，Series 要有名字
d = pd.concat({"re": ff["Mkt-RF"], "g": g}, axis=1, join="inner")  # 拼几个 Series
```
| 工具 | 按什么对齐 | 用途 |
|---|---|---|
| `df.join(s)` | 索引 | 往 DataFrame 上加列 |
| `pd.concat({...}, axis=1)` | 索引 | 几个 Series 拼成表 |
| `pd.merge(a, b, on=[...])` | 列 | 模块 2 主力：按 (permno, 月份) 合并 CRSP 与 Compustat |
- Series 没有 `.join`
- 验收：每次合并后打印 行数、起始月、结束月

## A4 时间位移
```python
cg      = c / c.shift(1)        # 第 t 行 = C_t / C_{t-1}
cg_lead = c.shift(-1) / c       # 第 t 行 = C_{t+1} / C_t
z_lag.index = z_lag.index + 1   # 按日期移动一个月
```
- `shift` 按**行**移动；有缺失月份时拿到的不是上个月。CRSP 个股序列常有缺口：按日期移动，或分组后再 shift
- 验收：抽一对日期核对（如"2020-03 的新值 = 2020-04 的旧值"）
- 坑：**前视偏差**——排序或回归用到的特征必须是当时已公布的（如用上一财年账面价值，并留出公布滞后）；错一期不报错

## A5 子样本与共同样本
```python
df.loc["1963-07":]
common = df.index.intersection(df_lead.index)
p0, p1 = pd.Period("2020-03", "M"), pd.Period("2020-06", "M")
d_ex = d.loc[~((d.index >= p0) & (d.index <= p1))]
```
- 比较两个结果前先确认样本相同（Day 12：236 对 235）

## A6 从对齐好的 df 取数组
```python
x4 = np.column_stack([1 + df["RF"].to_numpy(), df[["Mkt-RF", "SMB", "HML"]].to_numpy()])
cg_arr = df["cg"].to_numpy()
assert x4.shape[0] == cg_arr.shape[0] == len(df)
```
- 先在 DataFrame 完成全部对齐，再从同一个 df 取所有数组，用 assert 检查长度
- 坑：对齐之后忘了从 df 重新取 x，仍在用对齐前的旧数组

## 模块 2 新增、模块 1 未练过
`groupby`（按月算 NYSE 断点）、`qcut`（分组）、价值加权平均、`merge` 的一对多匹配

## 通用
- 函数内部只用传入的参数，不引用外层变量，也不与外层变量重名（D12 C2：函数内用了外层 df；D13：函数内 g 与全局 g 重名）
