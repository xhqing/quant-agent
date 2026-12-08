# Changelog

## [未发布]

### 变更（删掉第一篇末尾的「续篇」提示，2026-12-08）

- **为什么改**：用户指出该句不需要写——两篇的题目已标明（一）（二），文末再指一次属多余。
- **改了什么**：`docs/sharpe-tstat-1.md` 删除「续篇：分布层面的推导、夏普标准误、显著性与实务注意事项见 docs/sharpe-tstat-2.md」一句。
- **回归风险**：无——只删一行导航提示，正文与参考文献未动。

### 变更（《夏普比率与 t 检验 t 值的关系》拆成两篇，2026-12-08）

- **为什么改**：用户要求切分——前两部分（定义与核心恒等式）单独成篇、题目加「（一）」，后面的分布与检验内容另成一篇、题目加「（二）」；参考文献跟随各自实际引用，不再混在一张表里。
- **改了什么**：① 新增 `docs/sharpe-tstat-1.md`（87 行）：一、符号与口径约定；二、核心恒等式；参考文献只留 Sharpe (1994) [1]、Goodwin (1998) [2]，文末加续篇链接。② 新增 `docs/sharpe-tstat-2.md`（197 行）：原三～七章重编为一～五章（分布 / 标准误 / 显著性与区间 / 实务 / 速查），正文的 Lo (2002) 引用重编为 [1]，保留年化与 alpha-beta 两篇的姊妹篇链接。③ 删除原 `docs/sharpe-tstat.md`；`sharpe-annualize.md`、`alpha-beta.md` 的交叉引用改指新文件（定义指向（一），检验指向（二））。
- **回归风险**：无——内容逐字迁移，只改章节编号、引用编号与交叉链接；两篇均通过数学变量检查器。

### 变更（单侧检验里 $\mu_0$ 的处理写清楚：复合假设取边界，2026-12-07）

- **为什么改**：用户指出原句「代入 $\mu_0 = 0$」说不通——$H_0$ 是 $\mu_0\le 0$，不是 $\mu_0=0$；直接写「代入 0」读起来像把原假设当成了单点。
- **改了什么**：`docs/sharpe-tstat.md` 第 2.1 节改为先说明 $H_0:\mu_0\le 0$ 是**复合假设**、拒绝概率随真实均值递增、边界 $\mu_0=0$ 处最大，因此按边界构造统计量 $t=\bar D/(s_D/\sqrt n)$，对整族 $\mu_0\le0$ 都成立（其余情形更保守）。
- **回归风险**：无——统计量形式与分布结论不变，只是把「为什么取 0」讲清楚。

### 变更（删掉单侧检验理由里多余的多空解释，2026-12-07）

- **为什么改**：用户指出「这与组合做多还是做空无关……左尾用于是否显著为负」这段是显而易见的解释，不需要写进正文。
- **改了什么**：`docs/sharpe-tstat.md` 第 2.1 节只保留一句「金融研究关心的是「策略是否真的赚钱」，即 $\mu>0$ 这一侧，所以用单侧检验」，删去其后的多空与左尾说明。
- **回归风险**：无——只删冗余解释，$H_0/H_1$ 与推导未动。

### 变更（更正单侧检验的理由：与多空方向无关，2026-12-07）

- **为什么改**：上一版把「关心显著为负」归因为「做空策略」，是概念错误——$R_t$ 是策略的**实际收益率**，多空方向已经体现在正负里；一个以做空为主的组合同样可以有正的期望收益。单侧还是双侧只取决于研究问题的方向，与持有多头还是空头无关。
- **改了什么**：`docs/sharpe-tstat.md` 第 2.1 节改写该句——先点明「与多空无关」，再说明左尾只在「研究问题本身是是否显著为负」时才用（如负溢价检验、筛该做空的标的），并明确那是假设方向的选择。
- **回归风险**：无——只改理由表述，$H_0/H_1$、临界值与推导均未变。

### 变更（检验改为单侧：金融上只关心正向超额收益，2026-12-07）

- **为什么改**：用户指出金融领域要的结构是「有超额收益 / 主动收益」，即只关心 $\mu>0$ 的一侧；原稿把 $H_1$ 写成 $\mu\neq 0$（或 $\mu>0$），与后文「单边 5%」的判别口径不一致，也把不关心的一侧混进了备择假设。
- **改了什么**：① `docs/sharpe-tstat.md` 第 2.1 节改为 $H_0:\mu\le 0$ vs $H_1:\mu>0$，并补一句「关心策略是否真的赚钱，故用单侧；做空 / 风险暴露的情形对称取左尾」；第 3.1 节把「在 $H_0:\mu=0$ 下」改为「在边界 $\mu=0$ 下（$H_0$ 里对检验最不利的一点）」；第 5.2 节说明置信区间是双侧、与单侧检验不矛盾；第 5.3 节例子改用单侧 p 值（1,000 期 p≈0.057 不显著、1,260 期 p≈0.038 刚过线、2,520 期 p≈0.006 很稳）；5.1 补一句「误用双侧 1.96 会显得更不显著」。② `docs/alpha-beta.md` 第 4.2 节补：金融关心 $\alpha>0$，用单侧检验，5% 临界值约 1.645。
- **回归风险**：无——检验统计量与分布结论不变，只是备择假设与临界值口径统一到单侧；数值例子已按单侧重算。

### 变更（三篇文档按「变量先定义」重排，2026-12-07）

- **为什么改**：用户要求数学变量在首次使用之前必须有文字说明。按此规则自查，三篇都有「公式先出、解释在后」的地方（$R_t$/$B_t$ 在差分收益公式之后才解释、$\mu$ 在检验陈述之后才定义、$R_{i,t}$/$\alpha$/$\beta$/$\varepsilon_t$ 在市场模型之后才解释、$\rho_k$ 与 $\hat\sigma$ 同理）。
- **改了什么**：① `docs/sharpe-tstat.md` 第 1 节把 $R_t$、$B_t$、$n$、$D_t$ 的定义移到公式之前；第 2.1 节把 $\mu$、$\sigma^2$ 的定义移到检验陈述之前；文件末尾加 `<!-- math-vars-ok: T,alpha,beta -->`（姊妹篇链接里的跨篇符号）。② `docs/sharpe-annualize.md` 第 3.1 节先定义 $\rho_k$ 再给含 $\rho_k$ 的公式。③ `docs/alpha-beta.md` 第 1 节把 $R_{i,t}$、$R_{m,t}$、$R_{f,t}$、$\alpha$、$\beta$、$\varepsilon_t$ 的定义移到模型式之前；第 4.2 节先定义 $\hat\sigma$ 再给标准误公式。
- **回归风险**：无——只调整陈述顺序与补定义，公式、数值与结论均未变。

### 变更（$\sigma$ 的定义写明确，2026-12-07）

- **为什么改**：用户指出「其中 $\mu = E[D_t]$ 与 $\sigma$ 分别是差分收益的总体均值与总体标准差」这句里，$\sigma$ 是首次出现、却没有先给出「它是什么」的独立说明，读起来像两个符号被一句话带过。
- **改了什么**：`docs/sharpe-tstat.md` 第 2.1 节改为「其中 $\mu=E[D_t]$ 是差分收益的总体均值，$\sigma^2=\operatorname{Var}(D_t)$ 是它的总体方差，$\sigma$ 即总体标准差」，先定义方差再引出标准差。
- **回归风险**：无——只改定义句表述，公式与推导未动。

### 变更（删掉第 1 节第 2 条末句，2026-12-07）

- **为什么改**：用户指出该句冗余——「$n-1$ 口径」与「分子分母须同一条序列」前文已分别说明，末句重复且拖沓。
- **改了什么**：`docs/sharpe-tstat.md` 第 1 节第 2 条删除末句「本文沿用 $n-1$ 口径；恒等式只在分子分母使用同一个 $\bar{D}$ 与同一个 $s_D$ 时严格成立。」
- **回归风险**：无——删的是重复陈述，口径结论仍由前两句承担。

### 变更（明确本文术语口径：无论基准取什么都称夏普比，2026-12-07）

- **为什么改**：命名段只说了「行业里基准为风险组合时叫信息比率」，没说本文自己按哪一套写。用户要求明确：本文采用 Sharpe 本人的定义，不论基准取什么，都叫夏普比率。
- **改了什么**：① `docs/sharpe-tstat.md` 第 1.1 节增一段声明——本文沿用 Sharpe 原文用法（基准是 benchmark portfolio or security，未按基准切分名称），因此后文「夏普比」在基准为市场指数时等同于行业口径的信息比率；命名段措辞相应调整为「行业里常另称信息比率」。② `docs/alpha-beta.md` 第 6 节补一句：该表按行业惯例分名称，姊妹篇沿用 Sharpe 原文用法，两处数值定义相同、命名口径不同。
- **回归风险**：无——只补术语口径声明，公式、推导与数值均未变。

### 新增（`docs/alpha-beta.md`：alpha 与 beta 的收益分解；主文移出相关表述，2026-12-07）

- **为什么改**：用户要求主文不提 $\alpha$ / $\beta$，把这部分内容单独成篇——夏普比那篇的推导不需要它们，混在一起反而让符号体系变宽。
- **改了什么**：① 新增 `docs/alpha-beta.md`（7 节）：市场模型 → $\beta$ 与 $\alpha$ 的定义（含 $\beta$ 档位表）→ 收益分解与数值例子 → OLS 估计与 $\alpha$ 的 $t$ 检验（标准误公式、自由度 $n-2$）→ 年化口径（$\alpha\times P$、$\beta$ 不年化、年化后比值被放大 $\sqrt P$ 因而不能拿年化的 $t$ 去比 1.96）→ 五条常见误区（把主动收益当 $\alpha$、短样本估 $\alpha$、换基准 $\alpha$ 变、显著≠可交易、与夏普比混比）→ 与夏普比 / 信息比率的对照表 → 结论速查 → 参考文献（Sharpe 1964、Jensen 1968，DOI 经 Crossref 核对）。② `docs/sharpe-tstat.md` 删去 $\alpha$ / $\beta$ 那句术语区分（保留超额收益与主动收益的定义），姊妹篇一行加上指向新文的链接。
- **回归风险**：无——主文只删一句附加说明，推导与数值未动；新文为新文件。

### 变更（补齐首次出现即使用的变量定义，2026-12-07）

- **为什么改**：用户指出数学变量必须先定义再使用——原稿里 $R_f$ 在「分子是超额收益 $R_t-R_f$」处首次出现却没有说明含义；同类问题还有 $\sigma$ 与 $eta$。
- **改了什么**：① `docs/sharpe-tstat.md` 第 1.1 节在「基准取无风险利率」后补「记为 $R_f$」；第 2.1 节补明 $\mu=E[D_t]$ 与 $\sigma$ 分别是差分收益的总体均值与总体标准差；术语区分句补 $eta$ 的含义（对基准的敏感度）。② `docs/sharpe-annualize.md` 记号表把 $R_f$ 写进差分收益那一行（「基准取无风险利率 $R_f$ 时即超额收益 $R_t-R_f$」）。
- **回归风险**：无——只补定义，公式、推导与数值例子均未变。

### 变更（更正命名段依据：Sharpe 原文的基准不限于无风险利率，2026-12-07）

- **为什么改**：上一版把「夏普比是信息比率在「基准 = 无风险利率」时的特例」写在定义层面，读起来像「夏普比的定义把基准锁死为无风险利率」；而 Sharpe 1994 原文写的是「a benchmark portfolio or security」，基准本就可以是任意参照组合。
- **改了什么**：`docs/sharpe-tstat.md` 第 1.1 节改写——先引原文说明基准可为无风险资产或任意参照组合、比率本身只有一个；再说明**名字是行业惯例**（无风险基准叫夏普比、风险组合基准叫信息比率），并注明 Goodwin (1998) 的「信息比率更一般」属于推广与命名上的主张，不是两套定义。
- **回归风险**：无——只调整定义与命名的表述层次，公式、推导与数值例子均未变。

### 变更（补「夏普比是信息比率的特例」的说明，新增 Goodwin (1998) 文献，2026-12-07）

- **为什么改**：上一版只说「同一个式子、两个名字」，没说清两者的包含关系，读起来像「同一件事怎么有两个标准名称」，容易误解成两套定义。
- **改了什么**：`docs/sharpe-tstat.md` 第 1.1 节在定义式后补一句：**夏普比是信息比率在「基准 = 无风险利率」时的特例**（主动收益退化为超额收益、跟踪误差退化为组合自身标准差），引 Goodwin (1998)；文末新增 `### [3] Goodwin (1998)` 条目（FAJ 54(4): 34–43, DOI 10.2469/faj.v54.n4.2196，经 Crossref 核对）；把后文重复的特例说明压成一句「结论对任意基准成立，下文不再区分基准种类」。
- **回归风险**：无——只在定义层补关系说明与一条文献，推导、公式与数值例子均未变。

### 变更（术语更正：基准对应的比率名称，以及超额收益与 alpha 的区分，2026-12-07）

- **为什么改**：用户指出第 1 节前文用「绝对夏普 / 相对夏普」命名两种基准情形、紧接着又说「基准取无风险利率时即超额收益」，同一情形两套叫法；且「相对夏普」并非标准名称。同时确认「超额收益」与「alpha」是两个不同概念，需在文中分清。
- **改了什么**：`docs/sharpe-tstat.md` 第 1.1 节的命名段改写——基准取无风险利率时称为**夏普比**（分子即超额收益 $R_t-R_f$），基准取市场指数等参照组合时同一形式称为**信息比率**（分母即跟踪误差）；删除「绝对夏普 / 相对夏普」两个非标准叫法；增补一句区分超额收益（减无风险利率）、主动收益（减市场基准）与 alpha（经 $\beta$ 调整后的回归截距）。
- **回归风险**：无——只改术语与名称，定义式、推导与数值例子均未变。

### 变更（全文改用差分收益 $D_t$ 推导，超额收益只作一句特例说明，2026-12-06）

- **为什么改**：用户指出逻辑方向反了——先拿特例（超额收益）推导、再声称一般（差分收益）也成立，属于以偏概全；正确做法是直接在一般形式 $D_t=R_t-B_t$ 上推导，特例由代入得而，只提一句即可。
- **改了什么**：① `docs/sharpe-tstat.md` 全文符号由超额收益 $X_t$ 改为差分收益 $D_t=R_t-B_t$（含 $\bar D$、$s_D$、分布推导、delta method、置信区间与实务提醒），第 1 节只保留一句「基准取无风险利率时 $D_t$ 即超额收益 $R_t-R_f$，属特例，不单独推导」；口径第 1 条改为「基准可任意选，但 $\bar D$ 与 $s_D$ 必须来自同一条 $D_t$」；第 2.1 节与结论速查的“超额收益”同步改为“差分收益”；第 6 节第 4 条改为「基准口径必须一致」（无风险利率 / 市场指数两种情形分开说）。② `docs/sharpe-annualize.md` 同步改用 $D_t$（年化差分收益、记号表、自相关与复利两节的公式），保留一句「基准取无风险利率时即超额收益」。
- **回归风险**：无——推导步骤、分布结论、标准误公式与数值例子均未变，只换了符号与推导对象的一般性。

### 变更（主文第 1 节改为先定义差分收益，再用超额收益特例简化，2026-12-06）

- **为什么改**：用户指出定义顺序不对——夏普比严格定义在**差分收益**（基金收益减基准收益）上，超额收益只是「基准取无风险利率」的特例；原稿一上来就用超额收益，把特例当成了定义，也不方便说明「相对夏普」。
- **改了什么**：`docs/sharpe-tstat.md` 第 1 节拆成两小节：1.1 给出差分收益 $d_t=R_t-B_t$ 与夏普比的一般定义（基准取无风险利率是绝对夏普、取市场指数是相对夏普），1.2 声明本文采用基准=无风险利率的特例（超额收益 $X_t=R_t-R_f$）并说明理由；口径第 1 条由「必须用超额收益」改为「分子分母必须是同一条差分序列」，并注明换成市场指数基准时下文结论逐字成立。`docs/sharpe-annualize.md` 记号表同步标注超额收益是差分收益的特例。
- **回归风险**：无——恒等式、分布结论、数值例子与引用均未变，只调整定义层级的陈述顺序。

### 变更（第 1 节补一句「事后夏普」的术语解释，2026-12-06）

- **为什么改**：用户指出「Sharpe 定义的事后夏普」这个说法不自解释——读者不知道“事后”指什么、与什么相对。
- **改了什么**：`docs/sharpe-tstat.md` 第 1 节第 2 条在「事后夏普」后加括注：ex post 指用已实现的历史数据算出的比值，与之相对的是用预期收益与预测波动算出的事前夏普（ex ante）。
- **回归风险**：无——只加一句术语括注，不动口径、公式与推导。

### 变更（修复角标点击无反应：锚点改由条目标题承载，2026-12-06）

- **为什么改**：用户反馈点正文角标 `[1]` 无反应。排查 cmux 的 Markdown 渲染器（`Resources/markdown-viewer/markdown-sanitizer.js`）：其 `<a>` 元素只放行 `href` / `title`，`id` 与 `name` 会被剥离，所以原来的 `<a id="ref-…">` 锚点在渲染后消失，`href="#ref-…"` 自然找不到目标；而标题（`h1`–`h6`）的 `id` 是放行的，且渲染器会给标题自动生成 slug。
- **改了什么**：两篇文档的参考文献条目改为三级标题（`### [1] Sharpe (1994)` / `### [2] Lo (2002)`），正文角标改指标题已自动生成的 slug（`#1-sharpe-1994` / `#2-lo-2002`）；slug 已按渲染器算法实测（标题文字刻意保持 ASCII——中文标题在该算法下会被全部剔除、只剩 `heading`）。
- **回归风险**：无——书目内容、DOI 链接与章节指向说明不变，仅把锚点的承载物从行内 `<a>` 换成标题。

### 变更（参考文献编号改为上标角标一致的方括号数字，2026-12-06）

- **为什么改**：正文用上标 `[1]` / `[2]` 标记引用，而文末参考文献条条用的是 Markdown 有序列表的 `1.` / `2.`，两种编号形态不一致。
- **改了什么**：两篇文档的「参考文献」节把有序列表改为段落条目，条目以 `[1]` / `[2]` 开头，与正文角标一一对应；锚点 `ref-sharpe-1994` / `ref-lo-2002` 保留在条目开头，点击跳转不受影响。
- **回归风险**：无——只改编号呈现形式，书目内容、DOI 链接、§节指向说明与正文公式均未变。

### 变更（主文去掉代码相关内容，只做纯理论推导，2026-12-06）

- **为什么改**：用户要求本文只讲理论推导，不涉及代码实现——原稿第 1 节第 2 条拿表格软件的 `AVERAGE`/`STDEV` 函数当依据，还提到数值库的 `ddof` 默认值，把「定义口径」这件事讲成了「某个工具怎么算」。
- **改了什么**：`docs/sharpe-tstat.md` 第 1 节第 2 条删去公式示例与实现细节，改为纯文字口径：分母取 $n-1$ 的样本标准差；把分母换成总体标准差（除以 $n$）只会得到有偏的量，属口径偏差而非第二种定义。参考文献第 1 条的注同步删去指向该公式的一句（该句所指的公式已不在正文）。
- **回归风险**：无——只删代码示例与实现细节，$n-1$ 的口径结论与文献引用原样保留。

### 变更（正文引用改为上标角标，角标可点击跳转到参考文献，2026-12-06）

- **为什么改**：用户要求正文引用采用右上角角标形式，且角标本身带链接、点击后能跳到文末相应文献处；原稿用的是行内括注（如“（Sharpe, …, 1994）”“（经典讨论见本文末尾文献）”），没有可点击的定位点。
- **改了什么**：① `docs/sharpe-tstat.md` 三处行内括注改为上标编号引用（第 1 节 $n-1$ 口径 → [1]、第 3.3 节偏差校正 → [2]、第 4.1 节标准误经典结果 → [2]）；② `docs/sharpe-annualize.md` 两处改为上标引用（2.3 节 $\hat{S}_a=\sqrt P\hat S$ → [1]、2.5 节 $t=\hat S_a\sqrt T$ → [1]）；③ 两篇的参考文献条目加命名锚点 `ref-sharpe-1994` / `ref-lo-2002`，角标用 `<sup><a href="#…">[n]</a></sup>` 指向该锚点。
- **回归风险**：无——只改引用呈现方式与锚点，不动正文推导、公式与数值。

### 变更（两篇夏普文补「参考文献」节，引用文献下载归档，2026-12-06）

- **为什么改**：用户要求把引用文献落到文末参考文献节，并且引用文章要实际下载下来，而不只是口头报个题名——原稿只有文内一句作者年份 + 文末一行「延伸阅读」，既无完整书目信息，也没有本地存档。
- **改了什么**：① `docs/sharpe-tstat.md` 新增「参考文献」节（Sharpe 1994 与 Lo 2002，均带 DOI 与官网重印版链接，并注明各自支撑文中哪些节），删去原「延伸阅读」行；② `docs/sharpe-annualize.md` 新增「参考文献」节，引 Sharpe 1994 的 “Time Dependence” 节（在零自相关、多期收益为各期之和的假设下给出 $S_T=\sqrt T\,S_1$，与本文 2.3 节一致）；③ Sharpe 1994 的官方重印版已下载为 PDF（14 页、316 KB，含公式原图）并存于本机私有引用目录，**版权归 Institutional Investor，不入公开仓库**；书目信息经 Crossref 核对（21(1): 49–58，DOI 10.3905/jpm.1994.409501）。
- **回归风险**：无——只新增参考文献节与引用，不动推导、公式与数值；未将受版权保护的原文提交入库。

### 变更（夏普比标准差口径明确为 $n-1$ 并补权威出处，2026-12-06）

- **为什么改**：用户指出原文第 1 节第 2 条写成「主流用 $n-1$」不妥——无偏样本方差是可严格证明的结论、不是主流偏好，而夏普比的标准化差口径只有一种，应当直接写明并给出依据；原句既没出处，也没说清「除以 $n$ 算不算另一种定义」。
- **改了什么**：`docs/sharpe-tstat.md` 第 1 节第 2 条改写为「样本标准差取 $n-1$，这是定义口径」，补权威出处——Sharpe（*The Sharpe Ratio*, Journal of Portfolio Management, 1994）给出的事后夏普计算示例为 `AVERAGE(C1:C60)/STDEV(C1:C60)`，Excel 的 `STDEV` 即除以 $n-1$；并说明以总体标准差（如 numpy 默认 `ddof=0`）算得的是口径偏差、不是另一个夏普比定义。
- **回归风险**：无——只改一条口径说明并补引用，不动 $t=\sqrt{n}\hat{S}$ 的推导、分布结论与数值例子。

### 变更（年化夏普拆出单独成篇，主文只保留每期口径，2026-12-06）

- **为什么改**：用户 2026-12-06 要求把年化夏普的推导从主文拆出去另写一篇——主文只讲 $t=\sqrt{n}\hat{S}$ 这条不依赖时间尺度换算的恒等式，年化换算（$\hat{S}_a=\sqrt{P}\hat{S}$、$t=\hat{S}_a\sqrt{T}$）单独成篇，避免一篇里混着两套口径、读者分不清哪个结论依赖哪条假设。
- **改了什么**：① 新增 `docs/sharpe-annualize.md`（6 节、176 行）：年化的目的与记号 → 三步推导（期望线性放大 $P$ 倍、方差在「不相关」下放大 $P$ 倍、相除得 $\sqrt{P}$）→ 两条路径的数值验证（同为 0.794）→ 与 $t=\sqrt{n}\hat{S}$ 合流成 $t=\hat{S}_a\sqrt{T}$ → 三个前提与失效边界（自相关修正 $\sqrt{(1-\rho)/(1+\rho)}$、复利拖累把 0.794 降到 0.714、$P$ 的取值约定、波动聚集）→ 七条常见错误 → 报告口径清单 → 结论速查表；② `docs/sharpe-tstat.md` 删去 2.3「年化版本」整节、5.1 的年化阈值式、5.3 的年化数值表；5.3 改写为按期频夏普与样本量表述（$n>(1.645/\hat{S})^2$ 反解表 + 1,260 / 2,520 期两个 p 值例子）；第 1 节的「年化与非年化」条目改为「本文只讨论每期口径」；结论速查表删年化行、显著性阈值改为 $\hat{S}>t_{\text{crit}}/\sqrt{n}$；文末加一条指向姊妹篇的链接。
- **回归风险**：无——纯文档改动，不动策略代码、回测口径与 CI；主文删掉的年化结论在姊妹篇里完整保留并展开，两篇通过 $t=\hat{S}_a\sqrt{T}$ 互相引用，不存在口径丢失。

### 变更（T1 的转写稿路径改为常驻副本，2026-12-05）

- **为什么改**：T1 原先指的 `/tmp/xhs_transcript.txt` 在临时目录、会被清理，待排期后未必还在。转写方已把全文另存为 `/Users/mac/Downloads/xhs-video-transcript.txt`（5.9 KB，48 段带时间戳）。
- **改了什么**：`TODO.md` 的 T1 来源项改为优先用 Downloads 那份常驻副本，并注明 `/tmp` 原文件只是临时产物。
- **回归风险**：无——只改一条路径指向，不动待办内容、策略规则与代码。

### 新增（项目根 TODO.md 建立待办清单，首条记录隔夜交易策略回测，2026-12-05）

- **为什么改**：仓库一直没有 `TODO.md`，待办只散在对话里、事后无处可查。用户 2026-12-05 交办「把杨永兴的隔夜交易策略写成可回测代码 + 跑历史回测 + t 检验验证收益显著性」并要求先记入待办、等排期。
- **改了什么**：新建 `TODO.md`（头部写明编号规则、时间戳、四级紧急度与归档 / local 分流口径），首条 `**T1**` 逐条记录该研究任务——出处（小红书笔记 ID 与链接、本机视频与转写稿路径）、口播八条 + 铁律 + 前提、市值口径冲突（总市值 / 流通市值两个口径都跑）、画中画表格额外两条与 ST / 亏损 / 高质押剔除、数据与参数敏感性要求、t 检验的两个已知风险（自相关与持仓重叠、多重比较）、成本与成交约束、产出契约。
- **回归风险**：无——纯新增文档，不动策略代码、回测口径、参数与 CI。

### 新增（docs/sharpe-tstat.md：夏普比率与 t 检验 t 值关系的完整推导，2026-12-04）

- **为什么改**：用户要求把夏普比率与 t 值的关系梳理清楚、写出尽可能详细的数学推导步骤。此前只在对话里口头讲过，没有落盘成可查阅的文档；仓库缺少一份从定义到分布、从恒等式到置信区间的系统性推导材料。
- **改了什么**：① 新增 `docs/sharpe-tstat.md`（7 章、260 行）：符号与口径约定（超额收益、$n-1$ 样本标准差、年化因子）→ 核心恒等式 $t=\sqrt{n}\,\hat{S}$ 及其年化形式 $t=\hat{S}_a\sqrt{T}$ 的代数推导 → 分布层面（原假设下的中心 t 分布、一般情形的非中心 t 分布、样本夏普的小样本上偏）→ 标准误视角（delta method 完整推导 $\text{AsyVar}(\hat{S})=(1+S^2/2)/n$，以及与 t 型的等价关系）→ 显著性与置信区间（判别阈值、置信区间、样本长度与所需夏普的数值对照）→ 实务修正（厚尾、自相关与 HAC 标准误、自由度、无风险利率口径、多重检验）→ 结论速查表；② `.gitignore` 移除 `docs/` 忽略规则——该规则是仓库初建（`17a5239`）时把 `docs/` 当运行时产物加的，三个研究项目已于 `29606c1` 拆回独立仓库、原用途消失，正式文档需要入库。
- **回归风险**：无——纯新增文档，外加 `.gitignore` 放开一个此前从未被跟踪过的目录（`git log --all -- 'docs/*'` 为空）；不改任何策略代码、回测口径、CI 配置与依赖。

### 变更（会话角色改三级：agentLeader / subLeader / Worker，2026-11-25）

- **为什么改**：用户 2026-11-25 把全团队 Leader / Worker 重定义为三级角色（判据只看 cwd 所在项目 + 当前是否停在 `main`），全局 `~/.pi/agent/AGENTS.md` 与 `docs/agents-registry.md` 已改；本仓库与子项目里还留着旧口径——「本仓库任何分支 / worktree = Leader」「子项目任何 worktree = Worker」，会把子项目主工作区的 main 会话误当成 Worker，让它建不了 worktree、合不了 PR、发不了版。
- **改了什么**：① `AGENTS.md` 的「子项目任务归 Worker」一条改为三级角色定义（agentLeader = 本仓库主工作区 main 分支；subLeader = 子项目主工作区 main 分支；Worker = 任何项目的非 main 分支 worktree）；② `.pi/APPEND_SYSTEM.md` 第 3 节由「Leader / Worker」改写为「agentLeader / subLeader / Worker」，补上判据、各级职责与 `agent_call` 派活方式。
- **回归风险**：无——只改角色表述，不动 quant skill、策略代码与回测口径。

### 变更（团队统一为 pi-team：运行时表述更正为 pi，补充子项目工具强制说明，2026-11-24）

- **为什么改**：用户 2026-11-24 指出 `pi-alt` 已取消、团队统一为 pi-team，要求相关内容更正到 pi 模式。核对后发现：双语 README 仍写着「基于 Claude Code 构建」，与团队实际运行时（单一 `pi`）不符；规则文件里的「取消 pi-alt」表述也没有点明团队名。
- **改了什么**：① `README.md` / `README_cn.md` 的运行时表述由 Claude Code 改为 **pi**（链接到 `xhqing/pi-harness`），中英同步；② `AGENTS.md`「运行时」与 `.pi/APPEND_SYSTEM.md` 横幅明确「团队统一为 **pi-team**、只有一套运行时 `pi`」；③ `AGENTS.md` 子项目节补一条「规则与工具强制各归各」——子项目的规则文件、`.pi/`、门禁与工具强制都在它自己的仓库里，本仓库不写副本、不代管。
- **回归风险**：无——只改文档与规则表述，不动 quant skill、策略代码与回测口径。

### 变更（取消 pi-alt 双身份，`.pi-alt/` 并入 `.pi/`，2026-11-23）

- **为什么改**：用户 2026-11-23 决定取消 `pi-alt`（同一 harness 的第二身份），全团队统一到一套运行时 `pi`、一套规则。双身份带来的代价是工具要重写一遍、跨 agent 消息通道断链（私有身份没有 extensions，也就没有 intercom）、规则与文档各维护两份，而这些代价并不能换来「私有内容不上公开面」——那件事本来靠的是发布路径过滤 + 可见性判定。
- **改了什么**：① 删除 `.pi-alt/APPEND_SYSTEM.md`；② `AGENTS.md`「运行时」节由 pi / pi-alt 两支改为单一运行时 + 「开发路径按仓库可见性判定」，另两处 `pi-alt` 表述（子项目规则位置、quant skill 读取方）同步改；③ `.pi/APPEND_SYSTEM.md` 的运行时横幅与两处 `pi-alt` 表述改为单一运行时，私有子项目改述为「同样用 `.pi/`，按可见性走本地门禁」。
- **回归风险**：无——只改规则文件，不动研究代码、策略参数与回测口径。

## [0.1.2] - 2026-11-23

### 变更（三个研究项目抽回为独立仓库；登记私有数据仓 market-data-backup）

- **为什么改**：用户 2026-11-23 要求把 `Swing` / `Intraday` / `gridtrader` 从本仓库抽出来、各自恢复为独立仓库，作为 Mark 的子项目；同时把他早期建的、专门存放美股盘口数据的私有仓库 `market-data-backup`（数据挂在 Release 上）也列入子项目。直接起因：一个仓库同时装 agent 项目和研究项目，子项目的专属规则（数据源与 data_cache 口径、label 用哪个价、参数调优纪律、依赖管理方式）无法随 cwd 加载，worker 会话也起不在正确目录上。
- **改了什么**：① 删除 `Intraday/` / `Swing/` / `gridtrader/` 三个目录（内容已全部推到各自仓库，含并入期间的最新版）；② `AGENTS.md` 的「仓库结构：三个研究目录」整节改为「仓库结构：子项目」，列出六个子项目（三个公开 + 三个私有）与各自的职责 / 边界 / Leader-Worker 归属，并改写版本 / 改动记录 / quant skill / 数据产物的统一约定；③ `.pi/APPEND_SYSTEM.md` 第 2 节「三个研究目录」改为「子项目」；④ `.pi-alt/APPEND_SYSTEM.md` 同改；⑤ 双语 README 的「仓库版图 / Repository Landscape」改为指向三个子项目仓库，两处指向 `Swing/trend/STRATEGY.md` 的链接改为跨仓链接；⑥ VERSION 0.1.1 → 0.1.2，双语 README 徽章同步。
- **子项目侧（同批完成）**：三个仓库各自一个 PR——内容同步为并入期间的最新版、`AGENTS.md` 由指向本仓库的软链接改为实体文件、删失效的 `.pi/settings.json`、版权行改为 `xhqing and contributors`、补两份 CONTRIBUTING、VERSION 各 +1 patch（Intraday 0.1.2→0.1.3、Swing 0.1.1→0.1.2、gridtrader 0.1.2→0.1.3）；gridtrader 默认分支 `master` → `main`（GitHub rename API，分支保护随分支保留），`Swing/engine/data.py` 的 `PROJECT_ROOT` 修成仓库根。
- **回归风险**：无——本仓库不再承载研究代码；子项目的内容是并入期间的同一批文件（只是从目录搬回仓库），策略逻辑、参数与回测口径未变。注意本地旧 clone / 脚本里写死 `quant-agent/Swing` 这类路径的，需要改指向独立仓库（本机已按新布局重接：三个仓库克隆到 `~/Developer/{Intraday,Swing,gridtrader}`，运行时缓存随目录搬迁，私有 local 文件搬到 `~/.dev/private/<仓库名>/`）。

### 变更（登记私有子项目 hyperliquid-research-trial，2026-11-23）

- **为什么改**：用户 2026-11-23 要求把新建的私有仓库 `xhqing/hyperliquid-research-trial`（第二阶段考核）登记为本仓库的私有子项目；只列名与链接、不介绍内容。
- **改了什么**：① `AGENTS.md`「私有子项目（独立仓库）」由单条 NewsScoreStudy 改为列表，新增 `hyperliquid-research-trial`（含链接、private、Mark 负责），并合并「pi-alt-team 形态 + worktree 归属」那段；② `.pi-alt/APPEND_SYSTEM.md` 与 `.pi/APPEND_SYSTEM.md` 的 Leader / Worker 条由单一子项目改为两个子项目（Worker 表述泛化为「私有子项目的 worktree」）。
- **回归风险**：无——纯规则 / 登记文档，不涉研究代码、数据与回测口径。

### 变更（pi 帽 APPEND_SYSTEM 同步改 pi-alt 表述，2026-11-15）

- **为什么改**：`.dsh/` 已改为 `.pi-alt/`，但 `.pi/APPEND_SYSTEM.md` 仍写着「如果你在 DSH 下运行……见 `.dsh/`」，指向了已不存在的目录。
- **改了什么**：① 运行时横幅改为 pi / pi-alt 两支；② NewsScoreStudy 的形态描述由 `.dsh` 改为 `.pi-alt`；③ 末条「不要混用 `.dsh/…` 的 dsh-team 规则」改为 pi-alt-team。
- **回归风险**：无——纯规则文件表述。

### 变更（运行时身份换代：DSH → pi-alt，`.dsh` → `.pi-alt`，2026-11-15）

- **为什么改**：用户 2026-11-15 决定退役第二个 harness（DSH），改用同一个 pi harness 的第二身份 `pi-alt` 跑闭源 / 私有项目——命令 `pi-alt`、全局 `~/.pi-alt/agent`、项目级 `.pi-alt/`。理由：TUI、快捷键、斜杠命令、技能与扩展机制与 pi 完全一致，升级只做一次（`pi update --self`）。
- **改了什么**：① `.dsh/` 目录改名为 `.pi-alt/`，`APPEND_SYSTEM.md` 改写为 pi-alt 语义（pi 原生加载，无需插件）；② `AGENTS.md` 的「运行时」段由 pi / DSH 两支改为 pi / pi-alt 两支，另两处 DSH 表述同步改；③ 子项目 NewsScoreStudy 的形态描述改为 pi-alt-team。
- **回归风险**：无——不涉及研究代码、数据与回测口径；只替换运行时指令载体。
### 变更（同步子项目更名：TeamToolkit → agents-infra，2026-11-11）

- **为什么改**：用户 2026-11-11 决定把 Kit 名下的子项目 TeamToolkit 更名为 **agents-infra**（GitHub 仓库 `xhqing/TeamToolkit` → `xhqing/agents-infra`，全局 `~/.pi/agent` 里的引用与发布脚本目录同批改完）。本仓库 `AGENTS.md` 里还留着一处指向旧名的引用。
- **改了什么**：`AGENTS.md` 第 65 行（「工作规则」节末尾）那句「权威源见 TeamToolkit 仓库的 `pi/agent/AGENTS.md`」改为「权威源见 agents-infra 仓库的 `pi/agent/AGENTS.md`」；全仓库复查无其它 `TeamToolkit` / `team-toolkit` 残留引用。
- **回归风险**：无——纯文档改名引用，不涉及任何代码、数据或回测口径。

### 变更（项目更名为 quant-agent，2026-11-09）

- **为什么改**：用户 2026-11-09 正式规定 agent 项目命名统一为 `<职责>-agent`（全小写、连字符）。本项目（Mark）由 `QuantStrategistAgent` 更名为 `quant-agent`——名称最短且直接表明量化。
- **改了什么**：① 本地目录与 GitHub 仓库更名为 `quant-agent`；② `README.md` / `README_cn.md`、`AGENTS.md`、三个并入目录（`Intraday/` / `Swing/` / `gridtrader/`）的双语 README、`Swing/engine/data.py` 注释、`Swing/rotation/ROTATION.md` 等处的项目名与 GitHub 链接同步改名；③ 同批把文档里指向 Victor 项目名字（`DayTradingAgent` → `trading-agent`，含 `.claude/skills/quant/` 下的推导链接）改齐。

### 新增（CI 门禁：validate 检查 + main 分支 strict 保护）

- **为什么改**：用户 2026-11-03 立规「新建仓库一律必须 strict 模式的 PR CI」，并要求 28 个不合规的存量仓库统一执行最新标准。本项目此前在 PR 上没有门禁——改动合进 main 全靠人工把关，PR 可以拿旧 main 上通过的检查直接合并，回归防护存在缺口。本次补齐团队要求的「三件套」：PR 上真实跑的 CI 检查 + 挂成 required status check + `required_status_checks.strict = true`。
- **改了什么**（2026-11-03）：新增 `.github/workflows/validate.yml`（PR 与 main push 触发，检查名 `validate`）与 `.github/scripts/validate.py`（仓库卫生检查：必备文件存在、敏感文件未被跟踪、被跟踪文件不超过 10 MB、README 相对链接有效、Python / Shell 语法检查）；main 分支保护补挂 required check `validate` 并设 `strict=true`。
- **边界**：检查只做确定性、低误报的项目（required check 一旦误报就会卡住正常 PR，所以宁可少查）；不改动仓库任何原有内容。

## [Unreleased]

### 新增（私有子项目 NewsScoreStudy 重新登记，2026-11-12）

- **为什么改**：用户 2026-11-12 决定把 **NewsScoreStudy** 重新登记为 quant-agent 的 private 子项目；xhqing 名册只列项目名与链接、不介绍内容。
- **改了什么**：① 根 `AGENTS.md` 增「私有子项目」段（只列名与链接）；② `.pi/APPEND_SYSTEM.md` 与 `.dsh/APPEND_SYSTEM.md` 的 Leader / Worker 段改为「本仓库任何 worktree = Leader；NewsScoreStudy 的 worktree = Worker」；③ NewsScoreStudy 仓库本身改为 DSH 形态（`.dsh` + 实体 `AGENTS.md`，删除 `.pi`）。
- **回归风险**：无——只改规则归属，不涉及策略代码、数据或回测口径。

### 更正（Leader / Worker 定义：Agent 项目任何 worktree = Leader，2026-11-12）

- **为什么改**：用户 2026-11-12 重新定义 Leader / Worker——Leader / Worker 是 **Agent 项目 vs 它负责的子项目** 的概念，不是“主工作区 vs worktree”。Agent 项目任何分支 / worktree 根 = Leader；子项目任何分支 / worktree 根 = Worker。
- **改了什么**：`.pi/APPEND_SYSTEM.md` 与 `.dsh/APPEND_SYSTEM.md` 的 Leader / Worker 段同步改为“本仓库任何 worktree 都是 Leader；本项目没有独立子项目仓库，不产生 Worker”。
- **回归风险**：无——纯规则表述修正，不涉及代码、数据或回测口径。

### 变更（双团队形态：pi-team + dsh-team，2026-11-12）

- **为什么改**：用户 2026-11-12 决定把 quant-agent 改造成同一个 Agent 项目同时服务 pi-team（开源）与 dsh-team（闭源）的形态；同一个人、一套版本 / CHANGELOG，两套运行时规则分开。
- **改了什么**：
  - 根 `AGENTS.md` 只保留共享身份、量化铁律、产物契约、设计原则、工作流、数据约束与仓库结构；新增「运行时」分支：pi 读 `.pi/APPEND_SYSTEM.md`，DSH 读 `.dsh/APPEND_SYSTEM.md`。
  - `.pi/APPEND_SYSTEM.md` 收拢 pi-team 专属：pi 工作流、Leader / Worker、`agent_call`、嵌套规则读取、`.commit-cache.md`。
  - 新增 `.dsh/APPEND_SYSTEM.md`：dsh-team 专属，闭源策略 / 数据边界、DSH Worker、无 pi 工具。
  - quant skill 从 `.claude/skills/quant/` 迁到 `.agents/skills/quant/`（pi、DSH 共读）；删除 `.claude/` 与 `.pi/skills` 软链接。
  - 三个研究目录 `AGENTS.md` 与 Intraday 双语 README 的 skill 路径同步改为 `.agents/skills/quant/`；不再把 `~/.pi/agent` 当作共享规则源。
- **回归风险**：低——纯规则 / 目录形态调整，不涉及策略代码、回测口径或数据；skill 文件内容未改，仅路径迁移。


### 更正（并入历史表述：本仓库是单个提交接手，原历史在存档仓库里，2026-11-08）

- **为什么改**：上一版把并入说成「原仓库的提交历史完整保留在本仓库 git 历史里」，与事实不符——并入用的是 `git subtree add`（本地确实引入了完整历史），但 PR 走的是仓库规定的 **squash 合并**，历史在合进 main 时被压成一个提交。继续这么写等于给后来者一个错误前提（以为 `git log -- Intraday/` 能翻到原仓库的逐条提交）。
- **改了什么**：`README.md` / `README_cn.md` 的仓库版图说明、本条 CHANGELOG 的相应句子、以及 `Intraday/` / `Swing/` / `gridtrader/` 三个 `AGENTS.md` 的开头说明，统一改为「原仓库保留为只读存档、**完整提交历史在存档仓库里**；本仓库整块接手内容（单个提交）」。
- **原始历史仍在**：三个 GitHub 存档仓库（`xhqing/Intraday`、`xhqing/Swing`、`xhqing/gridtrader`）保存着并入前的全部提交；本地另有 `chore/absorb-subprojects` 分支留着 subtree 引入的那串历史。

### 变更（Intraday / Swing / gridtrader 三个子项目仓库并入本仓库成为三个目录，2026-11-08）

- **为什么改**：用户 2026-11-08 决定「这三个子项目退化为 Mark 仓库下面的三个目录」。三个研究项目各自占一个仓库，导致每次改动都要在三个仓库各走一遍 PR + CI + 发版流程，而它们其实是同一个研究方向的三条腿（日内 / 日 K 趋势 / 网格）；同时团队正在把「Agent 项目 ↔ 子项目」的关系改为完全独立，减少仓库数量是同一方向上的第一步。
- **改了什么**：
  - 三个仓库用 `git subtree add` 并入本仓库的 `Intraday/`、`Swing/`、`gridtrader/` 三个前缀，内容整块并入（三个 GitHub 远端仓库保留为只读存档，**它们原有的完整提交历史在存档仓库里**；本仓库是单个提交接手，不携带原仓库的逐条提交）。
  - 被忽略的数据与运行时产物（`Intraday/intraday/{data_cache,models,output}/`、`Swing/engine/{data_cache,output}/`、`Swing/rotation/output/`、`Intraday/DATA-LOCATION.local.md`）一并搬到新位置，保持原来的忽略口径；`__pycache__` 丢弃（可即时重生）。
  - 删除三个目录里已无意义的仓库级文件：`AGENTS.md` 软链接（改为各目录自己的实体 `AGENTS.md`，承载原 `.pi/APPEND_SYSTEM.md` 的全部硬约束）、`.pi/`、`.github/`（GitHub 不读子目录 workflow）、`LICENSE.md`（根许可证覆盖全仓库）、`VERSION`（版本权威收敛到仓库根）、`.commit-cache.md`。
  - 三份 `CHANGELOG.md` 添加「历史记录、自并入之日起定格」的说明并保留全部历史内容；新改动一律记本文件。
  - 仓库根 `AGENTS.md` 的「子项目清单」整节重写为「仓库结构：三个研究目录」＋「Leader / Worker 分工」，删掉已废止的「身份层软链接 + 能力层目录引用」机制描述与已移出名册的 NewsScoreStudy 条目；`README.md` / `README_cn.md` 的「Repository Landscape / 仓库版图」同步改为目录表，两处指向 `xhqing/Swing` 的链接改为仓库内相对路径。
  - 新增 `.pi/APPEND_SYSTEM.md`：把「动某个目录前先读它自己的 `AGENTS.md`」写成会话启动即加载的规则，并收拢三条跨目录底线（研究不接实盘 / 数据不入库 / 版本与记录单一口径）。
- **回归检查**：并入前三个仓库均与远端同步、工作区干净（已逐个核实）；`validate.py` 本地预检 126 个被跟踪文件全部通过（README 相对链接、Python 语法、敏感文件、大文件）。原 `quant` skill 未移动（实体在 `.claude/skills/quant/`）。

### 变更（项目规则文件本体统一改为 `AGENTS.md`，`CLAUDE.md` 弃用，2026-11-05）

- **为什么改**：用户 2026-11-05 立规「所有注册表项目与全局的规则文件本体统一用 `AGENTS.md`，`CLAUDE.md` 弃用」。pi 的上下文文件候选顺序是 `AGENTS.override.md` > `AGENTS.md` > `CLAUDE.md`（同一目录只加载第一个存在的），本体放在 `AGENTS.md` 后 `CLAUDE.md` 根本不参与加载——两份并存只会形成双份内容、随时漂移。
- **改了什么**：项目根 `CLAUDE.md` 改名为 `AGENTS.md`（实体本体，原先的 `AGENTS.md → CLAUDE.md` 软链接已删除）；项目内引用「项目 `CLAUDE.md` / 全局 `CLAUDE.md`」的条文、skill、hook、脚本与 README 同步改为 `AGENTS.md`。
- **回归检查**：加载顺序不受影响（`AGENTS.md` 本就排在 `CLAUDE.md` 之前）；子项目根目录的 `AGENTS.md` 软链接仍指向本项目 `AGENTS.md`，目标不变、照常解析。

### 变更（移除访问量徽章，配合停用集中式流量采集）

- **为什么改**：用户 2026-11-04 决定停用 xhqing 仓库的集中式访问量采集，同时不再在各仓库 README 展示访问量徽章。徽章的数据源必须由采集任务每天刷新，采集停掉之后徽章会冻结在旧值，而徽章文案写的是「Visits/day (14d)」——数字不再更新却仍显示成实时数据，留着反而误导读者。
- **改了什么**：`README.md` / `README_cn.md` 顶部徽章区删除那一枚 shields.io 访问量徽章（整行删除，数据源 `https://raw.githubusercontent.com/xhqing/xhqing/main/traffic/badges/<仓库名>.json`）；License / Version / Type 等其它徽章与正文一个字未动。
- **回归检查**：只删这一整行，徽章区所在的 `<p align="center">` / `<div>` 结构与相邻徽章不受影响；README 其余内容零改动。

### 变更（子项目 `.pi` 由软链接改为真实目录 + 资源引用：全局规矩 2026-10-30 修订）

- **为什么改**：全局 `~/.pi/agent/docs/agents-registry.md`「智能体专属文件归属与子项目映射（2026-10-30 修订）」取代 2026-10-17 版。旧形态把 `.pi` 整个挂成指向本项目的软链接，把「共享」和「独占」压在了同一个符号上：子项目要放自己的配置时无处安放，硬写进 `.pi` 等于直接写进本项目——会瞬间影响全部兄弟子项目、还进本项目 git 历史。而 `AGENTS.md` 没有 include / 导入机制，做超集只能靠复制、复制必然漂移。新规则分层：身份层（`AGENTS.md` 软链接）保持一致，能力层（`.pi/`）在子项目建真实目录、用 `settings.json` 以路径引用本项目资源目录，本地专属内容放子项目自己的目录——行为上是超集，结构上无副本、不漂移。
- **改了什么**：① 本文件（`AGENTS.md` 为指向它的软链接）「子项目清单」节标题改为「2026-10-30 修订」，规则段重写为两层模型（身份层软链接 / 能力层真实 `.pi/` + `settings.json` 路径引用），补上纪律（子项目 `.pi` 只允许追加，专属规则用 `APPEND_SYSTEM.md`、禁用 `SYSTEM.md`），并把子项目 worktree `NewsScoreStudy-code-review` 一并列入；② 子项目侧的 `.pi` 改造（删软链接 → 真实目录 + `settings.json`）：`Intraday` / `Swing` / `gridtrader` / `NewsScoreStudy`（`NewsScoreStudy-code-review` 为其 worktree，随仓库快进同步），各处具体变更与验证记在各自仓库的 CHANGELOG。本项目自己的 `.pi`（`skills -> ../.claude/skills`）不动。
- **验证**：据 pi 官方文档（`settings.md`「Resources」——项目 `.pi/settings.json` 的路径相对 `.pi` 解析、支持 `~`、路径可为目录并递归收集；`skills.md` / `extensions.md`——`.pi/{skills,extensions,prompts,themes}` 的自动发现照常生效）；在 `Intraday` 子项目目录实跑 `pi --approve -p --no-session`，技能列表里 `quant` 正常加载（经本项目 `.pi/skills -> ../.claude/skills` 解析），无 `settings.json` 解析报错。
- **规则出处**：全局 `~/.pi/agent/docs/agents-registry.md`「智能体专属文件归属与子项目映射（2026-10-30 修订）」节。

### 变更（新增子项目 NewsScoreStudy：由 Victor 移交本项目负责，2026-10-26 用户决定）

- **为什么改**：面试实操题研究仓库 `NewsScoreStudy`（评估「大模型给新闻打的分（-1~1）值不值得交易」）原归 Victor（DayTradingAgent），用户 2026-10-26 决定改由 Mark 负责——本项目正是量化策略研究岗，「信号值不值得交易」属策略研究范畴而非日内执行范畴。
- **改了什么**：① 「子项目清单」新增 NewsScoreStudy 条目（含路径 `/Users/xhq/Developer/NewsScoreStudy`、私有远程仓库 `xhqing/NewsScoreStudy`、内容与交付物、移交日期）；② 同节规则句里的「三个子项目根目录各挂两条软链接」改为「**各子项目（Intraday、Swing、gridtrader、NewsScoreStudy）**根目录各挂两条」，避免以后新增子项目时又出现写死的数字。仓库侧对应改动：该仓库根的 `AGENTS.md` / `.pi` 两条软链接已由指回 DayTradingAgent 改指本项目（加载 Mark 身份与 quant skill）。
- **边界与注意事项**：仓库物理位置未变，仍在原路径（`~/Developer/NewsScoreStudy`，与各子项目同级），**不在本项目目录内**；该仓库当前只有题目存档 + 原始数据 + 骨架，`PLAN.md` 未开写（用户尚未决定是否做该选题）。
- **回归风险**：无——只新增子项目清单条目与文档措辞，不动量化代码、数据与回测逻辑；`settle-repo-check` 收尾巡检从本次起把 NewsScoreStudy 纳入本项目「负责仓库必须干净」的检查范围（预期行为）。

### 变更（迁移收尾：CLAUDE.md 三处全局文档旧路径 `~/.claude/` → `~/.pi/agent/`）

- **为什么改**（2026-10-17）：全局权威源已于 2026-10-17 由 `~/.claude/` 迁至 `~/.pi/agent/`（见全局 `~/.pi/agent/docs/capability-sync.md`「2026-10-17 权威源迁移」），本项目 `CLAUDE.md` 仍残留三处迁移前旧路径引用（由跨会话迁移收尾任务检出）——旧路径在本机已不存在，引用悬空且会误导读者。
- **改了什么**（2026-10-17）：`CLAUDE.md`（`AGENTS.md` 为其软链）三处修正——① 「工作规则」节通用规范三件套句：全局 `~/.claude/CLAUDE.md` → `~/.pi/agent/CLAUDE.md`；② 「子项目清单」节标题句：`~/.claude/docs/agents-registry.md` → `~/.pi/agent/docs/agents-registry.md`；③ 同节 2026-10-17 规则段括号内的细则引用同步修正。历史 CHANGELOG 条目中的旧路径保持原样不改（历史记录照旧）。

### 变更（Agent 拟人名更名：Markowitz → Mark）

- **为什么改**（2026-10-17 用户决定）：用户要求把本项目 agent 的拟人名从「Markowitz」改为「Mark」（项目名 QuantStrategistAgent 不变）；全局命名注册表、全局 CLAUDE.md 缩写约定、xhqing 主页名册与采集脚本由 Kit 会话统一更新（CapabilityManagerAgent 镜像同步亦已提交）。
- **改了什么**（2026-10-17）：① `README.md` / `README_cn.md`——标题、正文 persona 称呼、logo alt、工作流图 alt 全部更名为 Mark；② `CLAUDE.md`（`AGENTS.md` 为其软链）——「Markowitz（马科维茨）」→「Mark（马克）」，正文全部现行指代同步；③ `.claude/skills/quant/SKILL.md` 与 `README.md`——核心 skill 描述与正文更名；④ `assets/logo.svg`——图内文字与 aria-label 更名；⑤ `assets/markowitz_workflow.svg` → `assets/workflow.svg`（文件名去掉旧名、按简单英文名规范改为 `workflow.svg`，图内文字与 aria-label 同步更名；README 引用同步）；⑥ `.commit-cache.md` 拟人名记录同步。历史条目保持原样不改。三个子项目（Intraday / Swing / gridtrader）现行引用同批更名（见各仓库 CHANGELOG）。

## [0.1.1] - 2026-10-17

### 变更（2026-10-17 新规：Agent 进驻子项目——新增 AGENTS.md 软链、子项目挂指回软链）

- **为什么改**（2026-10-17 用户决定）：全局规则修订「智能体专属文件归属与子项目映射（2026-10-17 修订）」，取代 2026-10-12 的「子项目一律不得存在」：智能体专属文件（`CLAUDE.md` / `AGENTS.md` / `.claude/` / 项目级 `.pi/`）的**实体只在 Agent 项目**；每个子项目根目录挂两条指回负责 Agent 的软链接（`AGENTS.md → ../<Agent项目>/AGENTS.md`、`.pi → ../<Agent项目>/.pi`，随仓库提交），在子项目目录开会话即继承负责 Agent 的身份 / 规则 / 技能 / 扩展 / 设置（「Agent 进驻子项目」）；后台开启 / 唤醒会话仍只能以 Agent 项目根目录为工作目录。
- **改了什么**（2026-10-17）：① 本项目新增 `AGENTS.md` 软链接（→ `CLAUDE.md`，与其它工具的项目指令约定名对齐）；② `CLAUDE.md`「子项目清单」节措辞更新为 2026-10-17 版（子项目不再携带实体副本、改挂两条指回本项目的软链接；quant skill 权威源仍只在本项目、不向子项目分发副本；后台会话仍只以本项目根为工作目录）；③ 三个子项目（Intraday / Swing / gridtrader）各新增 `AGENTS.md`、`.pi` 两条软链接（随各子项目仓库提交，见其 CHANGELOG）。

### 变更（「子项目清单」节改按 2026-10-12 新规表述：子项目不再携带智能体专属文件）

- **为什么改**（2026-10-12）：全局规则修订「智能体专属文件只属于 Agent 项目」（`~/.claude/docs/agents-registry.md`「智能体专属文件归属与子项目映射（2026-10-12 修订）」，取代原「子项目 `.claude/` 超集」规则）：`CLAUDE.md`、`AGENTS.md`、`.claude/`、项目级 `.pi/` 等只有 Agent 项目允许拥有，子项目一律不得存在；后台会话只能以 Agent 项目根目录为工作目录。
- **改了什么**（2026-10-12）：`CLAUDE.md`「子项目清单」节改写——删「`.claude/` 超集」「本文件全文随附」表述，改为新规口径（子项目不再携带智能体专属文件；quant skill 权威源只在本项目；后台会话只以本项目根目录为工作目录；引用全局 agents-registry「子项目映射」表）。三个子项目侧的遗留文件同一批清理完成（各子项目 CHANGELOG 有记）。

### 新增（`.pi/skills/` 软链接指向 `.claude/skills/`）

- **为什么改**（2026-09-19）：pi coding agent 的项目级 skill 查找路径在 `.pi/` 下，与 Claude Code 的 `.claude/skills/` 不同；用软链接把两边打通，避免维护两份副本、也避免分叉（`.claude/skills/` 仍是唯一权威源）。
- **改了什么**（2026-09-19）：新建 `.pi/` 目录，其下创建软链接 `skills -> ../.claude/skills`（相对路径，仓库整体移动后依然有效）。无文件复制，`quant` skill 真身仍在 `.claude/skills/quant/`。

### 变更（体系叙事修正：删去「交付 Victor 当加权投票员」叙事，确立独立开发定位）

- **为什么改**（2026-09-19 用户多次纠正后正式落地）：用户明确裁定——Markowitz 的量化策略是**独立开发**，与 DayTradingAgent 无关系；但 CLAUDE.md / README / workflow 图中长期写着「产出交给日内交易员 Victor 当加权投票员」，这套交付叙事与事实不符，且反复误导 AI 会话往 DTAgent 关联方向发挥。
- **改了什么**（2026-09-19）：① `CLAUDE.md`——定位句改为「量化策略独立开发，与 DayTradingAgent 等任何交易执行项目无依赖、无交付关系」；四步工作流第 4 步「交付加权投票员」改为「沉淀策略库」；「角色关系」块改为「独立边界」；其余 Victor 指代（留给 Victor 主观判断 / 由 Victor 侧触发 / 不干扰 Victor）改为中性表述；② `README.md` / `README_cn.md`——介绍段改独立开发口径，仓库版图删 DayTradingAgent 行，删「与 Victor 的关系」整节，workflow 图 alt 同步；③ `assets/markowitz_workflow.svg`——STEP 4「Deliver（One weighted vote for Victor）」改为「Library（策略库沉淀）」，底部 Victor 交付条改为「Independent by Design」独立边界条；④ 三个子项目 CLAUDE.md 嵌文同步刷新。保留项：schema.md / backtest.py 中 `g` 公式推导文档出处链接（指向 DayTradingAgent 仓库 notes）仅是参考文献引用、非交付关系，未动。

### 变更（quant skill 权威源回迁：本项目新建 `.claude/skills/quant/`；Intraday 可见性改公开口径）

- **为什么改**（2026-09-16 用户裁定）：① 超集规则要求 Agent 项目的 `.claude/` 为权威源，但本项目此前无 `.claude/` 目录，quant skill 真身悬在子项目 Intraday（权威源悬空）；② 实测 GitHub 上 Intraday 仓库为 PUBLIC，用户裁定文档统一改公开口径（不再保留「刻意保持私有」叙述）。
- **改了什么**（2026-09-16）：① 新建 `.claude/skills/quant/`——以 Intraday 副本（功能最新：含 A 股 ETF 股票池等 9 月演进）为权威基线整体迁入（11 个 git 跟踪文件：SKILL.md / README.md / schema.md / data-sources.md / backtest.py / data.py / confidence_table.json / strategies/×3+.gitkeep）；`data_cache/`（258MB K 线缓存）、`output/`、`__pycache__/` 等运行时数据不迁、留在 Intraday（`.gitignore` 既有规则天然覆盖）；② gridtrader 副本同步覆盖为权威版（diff 三处逐字节一致）；③ `CLAUDE.md` 中四处 skill 引用由「子项目 Intraday 的路径」改回本项目路径，子项目清单 Intraday 行同步改写；④ `README.md` / `README_cn.md`——自述段删「执行层 edge 公开等于自毁」保密叙述，仓库版图 Intraday 行改公开口径（可见性 public / 描述对齐 Intraday 实际研究内容）；⑤ 三个子项目 CLAUDE.md 嵌文同步刷新。

### 变更（体系概念修正：「公开门面 / 私有本体」作废，确立主仓库 + 三子项目结构）

- **为什么改**（2026-09-16 用户裁定）：只有以 Agent 结尾命名的仓库才是真 Agent 项目，「私有本体 / 公开门面」这套两分概念作废。原口径把 Intraday（原 QuantStrategistAgent 改名而来）当 Agent 项目、仅挂 gridtrader 一个子项目，Swing 与 Intraday 归属悬空，与实际（本仓库是 Markowitz 的 Agent 项目）不一致。
- **改了什么**（2026-09-16）：① `CLAUDE.md` 子项目清单更新为三个子项目（Intraday / Swing / gridtrader），并把正文中指向不存在路径的 `.claude/skills/quant/` 引用改为指向子项目 Intraday 的对应文件（本仓库无 `.claude/` 目录，quant skill 真身在 Intraday）；② `README.md` / `README_cn.md`——自述由「公开门面」改为「主仓库（agent 项目）」，仓库版图表格补子项目 / 协作方定位标注；③ 本文件全文同步进三个子项目的 CLAUDE.md（Swing 新建、gridtrader / Intraday 更新嵌文，diff 验证逐字节一致）。

### 变更（CLAUDE.md 删去「由 Claude Code 自动加载」说明句）

- **为什么改**：用户 2026-09-12 要求 CLAUDE.md 不再强调本文由 Claude Code 加载，团队全部项目的 CLAUDE.md 统一清理此类语句。
- **改了什么**（2026-09-12）：`CLAUDE.md` 开头角色定位行删去句尾「本文件由 Claude Code 在每次会话开头自动加载。」，角色描述本身保留。

### 变更（assets/logo.svg 副标题去中文）

- **为什么改**：全局规则新增「Logo / 图标资产文字一律用英文」（2026-09-12 用户立，起因 Swing 仓库 logo 副标题混入中文被指出）：logo 是面向全球读者的视觉标识，中文受众已有 README_cn.md 双语通道；且 SVG 中文依赖查看环境的字体回退，渲染不可控。本次为按新规批量清理存量。
- **改了什么**：`assets/logo.svg` 副标题「Quant Strategist · 量化策略师」→「Quant Strategist」。

## 0.1.0（2026-09-12）

### 新增

- **建仓（门面重组）**：Markowitz 项目体系重组——原私有 QuantStrategistAgent 仓库更名为 **Intraday**（私有，日内策略研究本体），本仓库以 **QuantStrategistAgent** 之名重建为**公开门面**。为什么重组：日内策略进入实盘化阶段须整体私有（执行层 edge 公开等于自毁），但 agent 的方法学、运行纪律与公开组件需要对外展示面（求职、能力证明、团队开源生态）——门面与本体分离，两边各得其所。旧链接（改名前收藏 / clone 过本仓的）经 GitHub 语义自然落到本门面。
- **初始内容**：Markowitz 角色纪律（CLAUDE.md，方法学层面、无策略参数）、双语门面 README（核心方法论 + 仓库版图 + 与 DayTradingAgent 的关系）、logo 与工作流图、MIT 许可证。
- **组件仓库**：[Swing](https://github.com/xhqing/Swing)（日 K 趋势策略完整文档）同日拆出独立公开；[gridtrader](https://github.com/xhqing/gridtrader) 原有公开。
