# 夏普比率与 t 检验 t 值的关系：完整推导

## 一、符号与口径约定

先把所有量和口径固定下来，否则后面所有恒等式都会因为定义不一致而失效。

### 1.1 夏普比的定义：差分收益口径

夏普比衡量的是「每单位风险的相对收益」。这里的「相对收益」在 Sharpe 的定义里就是**差分收益（differential return）**——基金收益与基准收益的逐期之差。设策略在第 $t$ 期的收益为 $R_t$、同期基准的收益为 $B_t$，共 $n$ 期，差分收益记为 $D_t$：

$$D_t = R_t - B_t,\qquad t = 1, 2, \ldots, n$$

**Sharpe 的原定义并不把基准限定为无风险利率**——论文原文写的是「a benchmark portfolio or security」，即基准可以是无风险资产，也可以是任意参照组合<sup><a href="#1-sharpe-1994">[1]</a></sup>。比率本身只有一个：

$$S = \frac{E[D_t]}{\sqrt{\operatorname{Var}(D_t)}}$$

区别落在**名字**上，而名字是惯例：基准取无风险利率（记为 $R_f$）时，这个比值被直接叫作**夏普比**（分子是超额收益 $R_t-R_f$，分母是组合自身的波动率）；基准取风险组合时，行业里常另称**信息比率**（information ratio，分母相应叫跟踪误差），Goodwin (1998) 也主张把信息比率当作更一般的度量、夏普比是它在无风险基准下的特例<sup><a href="#3-goodwin-1998">[3]</a></sup>。

**本文采用 Sharpe 本人的用法：不论基准取什么，都把这个比值称为夏普比。** 他原文的基准本就是「a benchmark portfolio or security」，并没有按基准把名称切开；因此本文后文出现的「夏普比」，在基准换成市场指数时，等同于行业口径下的信息比率。

顺带分清两个易混的词：**超额收益**专指减无风险利率的那部分（$R_t-R_f$），减市场基准得到的那部分叫主动收益（相对收益）。

**全文的推导都直接建立在 $D_t$ 这个一般形式上**，结论对任意基准成立，因此下文不再区分基准种类。

样本均值与样本标准差（分母取 $n-1$，即无偏样本方差）：

$$\bar{D} = \frac{1}{n}\sum_{t=1}^{n} D_t, \qquad s_D = \sqrt{\frac{1}{n-1}\sum_{t=1}^{n}(D_t - \bar{D})^2}$$

**样本夏普比率**定义为：

$$\hat{S} = \frac{\bar{D}}{s_D}$$

这里有三个容易混淆的口径，先说明：

1. **分子分母必须是同一条差分序列**。基准取无风险利率、市场指数或任意参照组合都可以，但 $\bar{D}$ 与 $s_D$ 必须来自同一条 $D_t$：把分母换成基准自身的波动、或把分子换成基金自身的均值，得到的都不是夏普比。
2. **样本标准差取 $n-1$，这是定义口径**。夏普比只有一种定义，其中的标准差就是样本标准差（分母 $n-1$）：Sharpe 定义的事后夏普（ex post，指用已实现的历史数据算出的那个比值；与之相对的是用预期收益与预测波动算出的**事前夏普** ex ante），分子是差分收益的样本均值、分母是差分收益的样本标准差<sup><a href="#1-sharpe-1994">[1]</a></sup>。不存在除以 $n$ 的另一种夏普比定义——把分母换成总体标准差（除以 $n$）只会得到一个有偏的量，属口径偏差，不是第二种定义。
3. **本文只讨论「每期」口径**。上面的 $\hat{S}$ 是每期夏普，全文不做任何时间尺度换算；跨频率比较所需的年化口径不在本文范围内。

---

## 二、核心恒等式：$t = \sqrt{n}\,\hat{S}$

### 2.1 检验什么

记差分收益的总体均值为 $\mu=E[D_t]$、总体方差为 $\sigma^2=\operatorname{Var}(D_t)$（$\sigma$ 即总体标准差），考虑对「平均差分收益是否为正」做单样本 t 检验：

$$H_0: \mu \le 0 \qquad \text{vs} \qquad H_1: \mu > 0$$

**金融研究关心的是「策略是否真的赚钱」，即 $\mu>0$ 这一侧，所以用单侧检验。** 这与组合做多还是做空无关——$R_t$ 是策略的**实际收益率**，多空方向已经体现在它的正负里，一个以做空为主的组合同样可以有正的期望收益。只有当研究问题本身就是「是否显著为负」时（例如检验某类资产是否存在负溢价、或要筛出该做空的标的），才对称地取左尾——那是假设方向的选择，不是多空部位的区分。

注意 $\mu = 0$ 等价于总体夏普 $S = \mu/\sigma = 0$（假设 $\sigma>0$）。

t 统计量的定义是「估计值减去原假设值，再除以估计值的标准误」：

$$t = \frac{\bar{D} - \mu_0}{s_D/\sqrt{n}}$$

代入 $\mu_0 = 0$：

$$t = \frac{\bar{D}}{s_D/\sqrt{n}}$$

### 2.2 代数推导

把分母里的 $\sqrt{n}$ 翻上去：

$$t = \frac{\bar{D}}{s_D/\sqrt{n}} = \frac{\bar{D}\sqrt{n}}{s_D} = \sqrt{n}\cdot\frac{\bar{D}}{s_D}$$

而 $\dfrac{\bar{D}}{s_D}$ 正是样本夏普 $\hat{S}$，于是得到**核心恒等式**：

$$\boxed{\,t = \sqrt{n}\,\hat{S}\,} \qquad \Longleftrightarrow \qquad \boxed{\,\hat{S} = \frac{t}{\sqrt{n}}\,}$$

**一句话解释**：t 统计量衡量「均值偏离 0 有多少个标准误」，夏普比率衡量「均值是波动率的多少倍」，而均值的标准误恰好等于 $s_D/\sqrt{n}$，两者只差一个 $\sqrt{n}$ 的缩放因子。

---

## 三、分布层面的联系：$\sqrt{n}\hat{S}$ 服从什么分布

上一节是纯代数恒等式，不依赖任何分布假设。这一节回答：这个 $t$（也就是 $\sqrt{n}\hat{S}$）在统计上服从什么分布，从而能给出 p 值和置信区间。

### 3.1 原假设下：中心 t 分布

假设 $D_t \stackrel{\text{iid}}{\sim} N(\mu, \sigma^2)$。正态样本有两个经典结论：

1. 样本均值：$\bar{D} \sim N\!\left(\mu, \dfrac{\sigma^2}{n}\right)$，标准化后 $\dfrac{\sqrt{n}(\bar{D}-\mu)}{\sigma} \sim N(0,1)$。
2. 样本方差：$\dfrac{(n-1)s_D^2}{\sigma^2} \sim \chi^2_{n-1}$。
3. 正态样本下 $\bar{D}$ 与 $s_D^2$ **相互独立**。

在边界 $\mu=0$ 下（$H_0:\mu\le 0$ 里对检验最不利的那一点），把 t 统计量改写为标准正态除以卡方根式：

$$t = \frac{\bar{D}}{s_D/\sqrt{n}} = \frac{\dfrac{\sqrt{n}\bar{D}}{\sigma}}{\sqrt{\dfrac{(n-1)s_D^2/\sigma^2}{n-1}}}$$

- 分子 $Y = \dfrac{\sqrt{n}\bar{D}}{\sigma} \sim N(0,1)$（因为 $\mu=0$）。
- 分母 $W = \sqrt{\dfrac{\chi^2_{n-1}}{n-1}}$。
- $Y$ 与 $W$ 独立。

按 t 分布的定义，$Y/W \sim t_{n-1}$。因此：

$$\boxed{\ \sqrt{n}\,\hat{S} \sim t_{n-1}\quad (\text{在 } H_0: S = 0 \text{ 下})\ }$$

自由度是 $n-1$，因为估计 $\bar{D}$ 时用掉了一个自由度（分母的 $s_D^2$ 基于离差 $D_t-\bar{D}$）。

### 3.2 一般情形：非中心 t 分布

若真实均值 $\mu \neq 0$，定义**总体夏普** $S = \mu/\sigma$。此时分子不再是中心正态：

$$Y = \frac{\sqrt{n}\bar{D}}{\sigma} \sim N\!\left(\frac{\sqrt{n}\mu}{\sigma},\, 1\right) = N\!\left(\sqrt{n}\,S,\, 1\right)$$

分母 $W$ 的分布不变（仍是 $\sqrt{\chi^2_{n-1}/(n-1)}$），且与 $Y$ 独立。于是：

$$\boxed{\ \sqrt{n}\,\hat{S} \sim t_{n-1}\bigl(\delta = \sqrt{n}\,S\bigr)\ }$$

即服从**自由度为 $n-1$、非中心参数 $\delta = \sqrt{n}S$ 的非中心 t 分布**。当 $S=0$ 时 $\delta=0$，退化为上一节的中心 t 分布。

这个结论说明：样本夏普 $\hat{S}$ 的分布完全由真实夏普 $S$ 和样本量 $n$ 决定，这正是「用夏普做统计推断」的理论基础。

### 3.3 一个必须知道的偏差

虽然 $\hat{S}$ 是 $S$ 的一致性估计，但在小样本下它是**有偏**的：当 $S \neq 0$ 时，$E[\hat{S}]$ 通常略大于 $S$（向上偏差），且样本量越小、真实夏普越高，偏差越明显。这是因为非中心 t 分布的期望不是简单的 $\delta/\sqrt{n}$ 关系。实务中比较不同期限的策略时，这个偏差会导致「短样本高夏普」被系统性高估，需要做偏差校正<sup><a href="#2-lo-2002">[2]</a></sup>。

---

## 四、从标准误视角看等价性：$\hat{S}/SE(\hat{S}) = t$

这是理解两者关系的第二个角度，也能解释「为什么有时候 $t \neq \sqrt{n}\hat{S}$」。

### 4.1 夏普比率的标准误（delta method 推导）

在 iid 正态假设下，样本夏普 $\hat{S}$ 的渐近方差有一个经典结果<sup><a href="#2-lo-2002">[2]</a></sup>。下面给出完整推导。

记一阶、二阶原点矩 $\mu_1 = E[D]$，$\mu_2 = E[D^2]$，$\sigma^2 = \mu_2 - \mu_1^2$。样本矩为：

$$m_1 = \bar{D} = \frac{1}{n}\sum_t D_t, \qquad m_2 = \frac{1}{n}\sum_t D_t^2$$

样本夏普可以写成这两个矩的函数：

$$\hat{S} = g(m_1, m_2) = \frac{m_1}{\sqrt{m_2 - m_1^2}}$$

**第一步：求 $(m_1, m_2)$ 的渐近协方差矩阵。** 由中心极限定理与矩的协方差公式：

$$\text{Cov}(\sqrt{n}\,m_1,\ \sqrt{n}\,m_2) = \begin{pmatrix} \sigma^2 & \mu_3 - \mu_1\mu_2 \\ \mu_3 - \mu_1\mu_2 & \mu_4 - \mu_2^2 \end{pmatrix}$$

正态分布的矩满足 $\mu_3 = \mu_1^3 + 3\mu_1\sigma^2$，$\mu_4 = \mu_1^4 + 6\mu_1^2\sigma^2 + 3\sigma^4$。代入化简：

- 协方差项：$\mu_3 - \mu_1\mu_2 = (\mu_1^3 + 3\mu_1\sigma^2) - \mu_1(\mu_1^2+\sigma^2) = 2\mu_1\sigma^2$
- 右下项：$\mu_4 - \mu_2^2 = (\mu_1^4 + 6\mu_1^2\sigma^2 + 3\sigma^4) - (\mu_1^2+\sigma^2)^2 = 4\mu_1^2\sigma^2 + 2\sigma^4$

令

$$\Sigma = \begin{pmatrix} \sigma^2 & 2\mu_1\sigma^2 \\ 2\mu_1\sigma^2 & 4\mu_1^2\sigma^2 + 2\sigma^4 \end{pmatrix}$$

**第二步：求梯度。** 在真值 $(\mu_1, \mu_2)$ 处（此时 $\sqrt{m_2-m_1^2} = \sigma$）：

$$\frac{\partial g}{\partial m_1} = \frac{1}{\sigma} + \frac{\mu_1^2}{\sigma^3} = \frac{\sigma^2 + \mu_1^2}{\sigma^3}, \qquad \frac{\partial g}{\partial m_2} = -\frac{\mu_1}{2\sigma^3}$$

记 $a = \dfrac{\sigma^2+\mu_1^2}{\sigma^3}$，$b = -\dfrac{\mu_1}{2\sigma^3}$。

**第三步：计算二次型 $\nabla g'\,\Sigma\,\nabla g$。**

$$a^2\Sigma_{11} = \frac{(\sigma^2+\mu_1^2)^2}{\sigma^6}\cdot\sigma^2 = \frac{(\sigma^2+\mu_1^2)^2}{\sigma^4}$$

$$2ab\,\Sigma_{12} = 2\cdot\frac{\sigma^2+\mu_1^2}{\sigma^3}\cdot\left(-\frac{\mu_1}{2\sigma^3}\right)\cdot 2\mu_1\sigma^2 = -\frac{2\mu_1^2(\sigma^2+\mu_1^2)}{\sigma^4}$$

$$b^2\Sigma_{22} = \frac{\mu_1^2}{4\sigma^6}\left(4\mu_1^2\sigma^2 + 2\sigma^4\right) = \frac{2\mu_1^4 + \mu_1^2\sigma^2}{2\sigma^4}$$

三项相加，通分到 $\sigma^4$，分子为：

$$(\sigma^4 + 2\mu_1^2\sigma^2 + \mu_1^4) - (2\mu_1^2\sigma^2 + 2\mu_1^4) + \left(\mu_1^4 + \tfrac{1}{2}\mu_1^2\sigma^2\right) = \sigma^4 + \tfrac{1}{2}\mu_1^2\sigma^2$$

即 $\nabla g'\,\Sigma\,\nabla g = \sigma^4\left(1 + \dfrac{\mu_1^2}{2\sigma^2}\right) = \sigma^4\left(1 + \dfrac{S^2}{2}\right)$。

**第四步：由 delta method 得到渐近方差。**

$$\text{AsyVar}(\hat{S}) = \frac{1}{n}\,\nabla g'\,\Sigma\,\nabla g = \frac{1 + S^2/2}{n}$$

于是夏普比率的标准误为：

$$\boxed{\ SE(\hat{S}) \approx \sqrt{\frac{1 + S^2/2}{n}}\ }$$

### 4.2 在 $H_0: S = 0$ 下的等价

把 $S = 0$ 代入上式：$SE(\hat{S}) = \sqrt{1/n} = 1/\sqrt{n}$。此时 Wald 统计量：

$$\frac{\hat{S}}{SE(\hat{S})} = \frac{\hat{S}}{1/\sqrt{n}} = \sqrt{n}\,\hat{S} = t$$

**这解释了最本质的联系**：t 检验统计量就是「夏普比率除以它自己的标准误」，而原假设下夏普的标准误恰好等于 $1/\sqrt{n}$。

### 4.3 什么时候两者不等

当 $S \neq 0$ 时，标准误里多了 $S^2/2$ 这一项，两种口径出现分歧：

$$\text{Wald 型} = \frac{\hat{S}}{SE(\hat{S})} = \frac{\sqrt{n}\,\hat{S}}{\sqrt{1 + S^2/2}} \neq \sqrt{n}\,\hat{S} = \text{t 型}$$

原因是：t 检验构造分母时用的是「原假设 $\mu=0$ 下」的均值不确定性，而 Wald 的标准误允许 $\mu$ 自由取值，两者在 $\mu \neq 0$ 时不一致。**做假设检验时应当用 t 型（$\sqrt{n}\hat{S}$，服从 $t_{n-1}$）；做区间估计时用 delta method 的标准误更准确。**

---

## 五、显著性与置信区间

### 5.1 判别阈值

在 $H_0$ 下 $\sqrt{n}\hat{S} \sim t_{n-1}$。给定显著性水平 $\alpha$（单边），临界值为 $t_{1-\alpha,\,n-1}$，则「平均差分收益显著为正」的条件是：

$$\sqrt{n}\,\hat{S} > t_{1-\alpha,\,n-1} \quad \Longleftrightarrow \quad \hat{S} > \frac{t_{1-\alpha,\,n-1}}{\sqrt{n}}$$

大样本下 $t_{1-\alpha,n-1} \approx z_{1-\alpha}$：本文用单侧，5% 对应约 1.645（若误用双侧的 1.96，同样的数据会显得更不显著）。

### 5.2 夏普比率的置信区间

由 $\sqrt{n}\hat{S} \sim t_{n-1}$ 反解，中心 $1-\alpha$ 置信区间为：

$$\hat{S} \pm \frac{t_{1-\alpha/2,\,n-1}}{\sqrt{n}}$$

区间是**双侧**的（回答「值落在哪」），与上面的单侧检验不矛盾——两者回答的问题不同。更精确的区间要用非中心 t 分布反解非中心参数 $\delta$，再换算 $S = \delta/\sqrt{n}$（当要求区间不包含偏差影响时）。

### 5.3 数值例子：为什么需要长样本

取单边 5% 临界值 $t \approx 1.645$（大样本近似正态），由 $\hat{S} > 1.645/\sqrt{n}$ 反解出达到显著所需的样本量：

$$n > \left(\frac{1.645}{\hat{S}}\right)^2$$

| 每期夏普 $\hat{S}$ | 所需样本量 $n$ | 日频（$P=252$）约合 |
|---|---|---|
| 0.02 | 6,765 期 | 26.9 年 |
| 0.05 | 1,082 期 | 4.3 年 |
| 0.10 | 271 期 | 1.1 年 |
| 0.20 | 68 期 | 0.27 年 |

再看一个正向例子（日频 $\hat{S}=0.05$，单侧 5%）：样本 1,000 期时 $t = 0.05\times\sqrt{1000}\approx 1.581$，自由度 999，单侧 p 值约 0.057，**不显著**；样本增至 1,260 期时 $t\approx 1.775$，单侧 p 值约 0.038，刚过线；到 2,520 期时 $t\approx 2.510$，单侧 p 值约 0.006，已经很稳。

**结论**：同样的每期夏普，样本越长 t 值越大、越容易被统计确认；短样本里的高夏普很可能只是噪声。这正是「夏普必须与样本量一起报告」的数学原因。

---

## 六、实务中的修正与注意事项

以上推导都建立在「iid + 正态」的理想假设上。真实收益数据会违反这些假设，需注意：

1. **非正态与厚尾**。若收益不服从正态但 iid 且方差有限，由中心极限定理，$\bar{D}$ 渐近正态，$\sqrt{n}\hat{S}$ 渐近服从标准正态，大样本下结论近似成立；小样本下尾部偏厚会让 p 值偏低，高估显著性。
2. **自相关与异方差**。这是最需要警惕的。若收益存在序列相关或波动率聚集，普通标准误 $s_D/\sqrt{n}$ 不再正确，核心恒等式 $t = \sqrt{n}\hat{S}$ 虽仍是代数事实，但**据此得到的 p 值不再有效**。此时应改用 Newey–West（HAC）标准误，正确的 t 统计量变为 $\hat{S}/SE_{\text{HAC}}$，其中 $SE_{\text{HAC}}$ 纳入了自协方差项，一般不再等于 $1/\sqrt{n}$，于是 $t \neq \sqrt{n}\hat{S}$。
3. **自由度的处理**。严格用 $n-1$；当 $n$ 很大（如上千个交易日）时 t 分布与标准正态几乎重合，用 $z$ 近似即可，误差可忽略。
4. **基准口径必须一致**。若基准取无风险利率（即把差分收益算成超额收益），日频要减的是日无风险利率 $R_f^{\text{daily}} = (1+R_f^{\text{annual}})^{1/252}-1$，不能把年化无风险利率直接减到日收益上；若基准取市场指数，则要保证基准与基金在同一频率、同一复权口径上。夏普和 t 检验必须用同一条差分序列。
5. **多重检验与数据挖掘偏差**。如果试了很多策略、挑出夏普最高的那个，它的 t 值会因为选择偏差而系统性偏大，此时单个 t 检验的 p 值失效，需要做多重比较校正（如 Bonferroni、White's Reality Check、逐步法等）。

---

## 七、结论速查

| 场景 | 关系式 | 说明 |
|---|---|---|
| 样本期数 $n$ | $t = \sqrt{n}\,\hat{S}$ | 纯代数恒等式，无条件成立 |
| $H_0: S=0$ 下分布 | $\sqrt{n}\hat{S}\sim t_{n-1}$ | 自由度 $n-1$ |
| 一般分布 | $\sqrt{n}\hat{S}\sim t_{n-1}(\delta=\sqrt{n}S)$ | 非中心 t 分布 |
| 夏普标准误 | $SE(\hat{S})=\sqrt{(1+S^2/2)/n}$ | $S=0$ 时退化为 $1/\sqrt{n}$ |
| 显著性阈值 | $\hat{S} > t_{\text{crit}}/\sqrt{n}$ | 大样本 $t_{\text{crit}}\approx 1.645$（单边 5%） |

**一句话总结**：夏普比率和 t 值是同一个东西的两种标度——t 值是把夏普按「样本量平方根」放大后的统计量，因此检验「夏普是否显著不为零」等价于检验「平均差分收益是否显著不为零」，而样本量 $n$ 决定了两者之间的换算比例。

**姊妹篇**：年化换算 $\hat{S}_a=\sqrt{P}\,\hat{S}$ 与 $t=\hat{S}_a\sqrt{T}$ 的完整推导见 `docs/sharpe-annualize.md`；$\alpha$、$\beta$ 的定义、收益分解与显著性检验见 `docs/alpha-beta.md`。

---

## 参考文献

### [1] Sharpe (1994)

Sharpe, William F. “The Sharpe Ratio.” *The Journal of Portfolio Management*, 1994, 21(1): 49–58. DOI: [10.3905/jpm.1994.409501](https://doi.org/10.3905/jpm.1994.409501). 作者官网重印版（全文）：<https://web.stanford.edu/~wfsharpe/art/sr/sr.htm>。本文第 1 节的 $n-1$ 样本标准差口径与 $t=\hat{S}\sqrt{T}$ 的说法均出自此文。

### [2] Lo (2002)

Lo, Andrew W. “The Statistics of Sharpe Ratios.” *Financial Analysts Journal*, 2002, 58(4): 36–52. DOI: [10.2469/faj.v58.n4.2453](https://doi.org/10.2469/faj.v58.n4.2453)。本文第 3.3 节的小样本上偏与第 4.1 节的夏普标准误（delta method）依据此文。

### [3] Goodwin (1998)

Goodwin, Thomas H. “The Information Ratio.” *Financial Analysts Journal*, 1998, 54(4): 34–43. DOI: [10.2469/faj.v54.n4.2196](https://doi.org/10.2469/faj.v54.n4.2196)。本文第 1.1 节「夏普比是信息比率的特例、信息比率是更一般的度量」的说法依据此文。

<!-- math-vars-ok: T,alpha,beta -->
