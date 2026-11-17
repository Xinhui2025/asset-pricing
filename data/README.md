# 数据说明

原始数据放在 `data/raw/`，处理后数据放在 `data/processed/`，两者均不入 Git（见 `.gitignore`）；本文件入 Git。WRDS 账号信息不写入仓库。

## Ken French 三因子（月度）

| 项目 | 内容 |
|---|---|
| 文件名 | `data/raw/F-F_Research_Data_Factors.csv` |
| 来源 | Kenneth R. French Data Library，Fama/French 3 Factors（CSV） |
| 网址 | https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html |
| 下载日期 | 2026-10-27 |
| 查询条件 | 无（直接下载 CSV） |
| 版本 | 文件头注明由 202609 CRSP 数据库生成 |
| RF 来源 | 文件头注明：1 个月国库券利率 202405 前取自 Ibbotson Associates，202406 起取自 ICE BofA US 1-Month Treasury Bill Index |
| 结构 | 先为月度表，其后为年度表；列为 Mkt-RF、SMB、HML、RF |
| 单位 | 百分数（读取后除以 100） |
| 月度样本期 | 1926-07 至 2026-09，共 1203 个月；无缺失、无 −99.99 |
| 读取 | `ap.data.load_ff3(path)`：自动定位表头、截去年度表、转为小数 |
| 使用 | Day 1、Day 3、Day 4、Day 5 |
