# CRSP CIZ 代码对照表（Q26，草稿）

标注"已核实"的条目附出处；其余为根据 Day 14 T4 取值分布与模型记忆的推断，**待对照 WRDS Variable Descriptions 核实**。

## MthRetFlg（月度收益标记）——已核实

出处：WRDS CIZ 讲座材料（https://wrds-www.wharton.upenn.edu/documents/2084/Webinar.pdf），第 19 页附近 "Monthly Return Flag"。

| 代码 | 含义 |
|---|---|
| CR | Compounded Return（复合收益） |
| DE | Compounded Return – Delists（含退市收益） |
| IP | Compounded Return – Incomplete Period（不完整期间） |
| MP | Compounded Return – Missing Price(s)（有缺失价格） |
| GP | Gap Between Prices is too Large（价格间隔过大） |
| NS | New Security（新证券） |
| NT | Not Tracked（未追踪；收益缺失） |

## 筛选条件（Day 15 Q24 使用）——待核实

8 个条件合起来：美国注册公司在 NYSE/AMEX/Nasdaq 上市的普通股（大致对应旧格式 shrcd 10/11、exchcd 1/2/3，待核实）。

| 列 | 保留 | 其他取值（推断） |
|---|---|---|
| ShareType | NS 普通股 | AD 美国存托凭证（ADR）；SB、UG、CE 待查 |
| SecurityType | EQTY 股权 | FUND 基金；DERV 衍生品 |
| SecuritySubType | COM 普通股 | ETF；CEF 封闭式基金；ATR、UNK 待查 |
| USIncFlg | Y 美国注册 | N 非美国注册 |
| IssuerType | ACOR、CORP 公司 | REIT 房地产投资信托 |
| PrimaryExch | N NYSE；A AMEX；Q Nasdaq | R、B 待查；X 已不在交易所上市（退市行） |
| ConditionalType | RW、NW 正常发行 | 其余为附条件交易（如 when-issued），待查 |
| TradingStatusFlg | A 正常交易 | D 已退市；H 停牌；S 暂停；X 待查 |

## 数据中确认的事实（Day 15）

- TradingStatusFlg = D 的行全部是该股票的最后一行（清洗后 25,769 行，0 例 D 之后再出现）
- 退市月的 A/D 重复中，D 行的 ShareType、SecurityType 为空，PrimaryExch = X
