# 夏普比率与 t 检验 t 值的关系（二）：分布、显著性与实务

> 承接 `docs/sharpe-tstat-1.md`（定义与核心恒等式）；本篇从分布层面接着推。

## 一、分布层面的联系：$\sqrt{n}\hat{S}$ 服从什么分布

第一篇给出的是纯代数恒等式，不依赖任何分布假设；本篇回答：这个 $t$（也就是 $\sqrt{n}\hat{S}$）在统计上服从什么分布，从而能给出 p 值和置信区间。

### 1.1 原假设下：中心 t 分布

假设 $D_t \stackrel{\text{iid}}{\sim} N(\mu, \sigma^2)$。正态样本有两个经典结论：

1. 样本均值：$\bar{D} \sim N\!\left(\mu, \dfrac{\sigma^2}{n}\right)$，标准化后 $\dfrac{\sqrt{n}(\bar{D}-\mu)}{\sigma} \sim N(0,1)$。
2. 样本方差：$\dfrac{(n-1)s_D^2}{\sigma^2} \sim \chi^2_{n-1}$。左端其实就是**标准化离差平方和**——由 $s_D^2=\dfrac{1}{n-1}\sum_t(D_t-\bar D)^2$ 得 $(n-1)s_D^2=\sum_t(D_t-\bar D)^2$，再除以 $\sigma^2$ 就是 $\sum_t\big((D_t-\bar D)/\sigma\big)^2$。离差有 $n$ 个，却满足 $\sum_t(D_t-\bar D)=0$ 这一条约束，只有 $n-1$ 个能独立变动，所以它是 $n-1$ 个标准正态的平方和——自由度按定义就是 $n-1$，分子里那个 $n-1$ 与自由度是同一个数。若把 $\bar D$ 换成真值 $\mu$，约束消失，得到 $\chi^2_n$；被减掉的那一个自由度，正是估计均值时用掉的。这是**正态样本**的精确结论（Cochran 定理）；收益不服从正态时只有大样本近似。
3. 正态样本下 $\bar{D}$ 与 $s_D^2$ **相互独立**。

在边界 $\mu=0$ 下（$H_0:\mu\le 0$ 里对检验最不利的那一点），把 t 统计量改写为标准正态除以卡方根式：

$$t = \frac{\bar{D}}{s_D/\sqrt{n}} = \frac{\dfrac{\sqrt{n}\bar{D}}{\sigma}}{\sqrt{\dfrac{(n-1)s_D^2/\sigma^2}{n-1}}}$$

- 分子 $Y = \dfrac{\sqrt{n}\bar{D}}{\sigma} \sim N(0,1)$（因为 $\mu=0$）。
- 分母 $W = \sqrt{\dfrac{\chi^2_{n-1}}{n-1}}$。
- $Y$ 与 $W$ 独立。

按 t 分布的定义，$Y/W \sim t_{n-1}$。因此：

$$\boxed{\ \sqrt{n}\,\hat{S} \sim t_{n-1}\quad (\text{在 } H_0: S = 0 \text{ 下})\ }$$

自由度是 $n-1$，因为估计 $\bar{D}$ 时用掉了一个自由度（分母的 $s_D^2$ 基于离差 $D_t-\bar{D}$）。

### 1.2 一般情形：非中心 t 分布

若真实均值 $\mu \neq 0$，定义**总体夏普** $S = \mu/\sigma$。此时分子不再是中心正态：

$$Y = \frac{\sqrt{n}\bar{D}}{\sigma} \sim N\!\left(\frac{\sqrt{n}\mu}{\sigma},\, 1\right) = N\!\left(\sqrt{n}\,S,\, 1\right)$$

分母 $W$ 的分布不变（仍是 $\sqrt{\chi^2_{n-1}/(n-1)}$），且与 $Y$ 独立。于是：

$$\boxed{\ \sqrt{n}\,\hat{S} \sim t_{n-1}\bigl(\delta = \sqrt{n}\,S\bigr)\ }$$

即服从**自由度为 $n-1$、非中心参数 $\delta = \sqrt{n}S$ 的非中心 t 分布**。当 $S=0$ 时 $\delta=0$，退化为上一节的中心 t 分布。

这个结论说明：样本夏普 $\hat{S}$ 的分布完全由真实夏普 $S$ 和样本量 $n$ 决定，这正是「用夏普做统计推断」的理论基础。

### 1.3 一个必须知道的偏差

虽然 $\hat{S}$ 是 $S$ 的一致性估计，但在小样本下它是**有偏**的：当 $S \neq 0$ 时，$E[\hat{S}]$ 通常略大于 $S$（向上偏差），且样本量越小、真实夏普越高，偏差越明显。这是因为非中心 t 分布的期望不是简单的 $\delta/\sqrt{n}$ 关系。实务中比较不同期限的策略时，这个偏差会导致「短样本高夏普」被系统性高估，需要做偏差校正<sup><a href="#1-lo-2002">[1]</a></sup>。

---

## 二、从标准误视角看等价性：$\hat{S}/SE(\hat{S}) = t$

这是理解两者关系的第二个角度，也能解释「为什么有时候 $t \neq \sqrt{n}\hat{S}$」。

### 2.1 夏普比率的标准误（delta method 推导）

在 iid 正态假设下，样本夏普 $\hat{S}$ 的渐近方差有一个经典结果<sup><a href="#1-lo-2002">[1]</a></sup>。下面给出完整推导。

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

### 2.2 在 $H_0: S = 0$ 下的等价

把 $S = 0$ 代入上式：$SE(\hat{S}) = \sqrt{1/n} = 1/\sqrt{n}$。此时 Wald 统计量：

$$\frac{\hat{S}}{SE(\hat{S})} = \frac{\hat{S}}{1/\sqrt{n}} = \sqrt{n}\,\hat{S} = t$$

**这解释了最本质的联系**：t 检验统计量就是「夏普比率除以它自己的标准误」，而原假设下夏普的标准误恰好等于 $1/\sqrt{n}$。

### 2.3 什么时候两者不等

当 $S \neq 0$ 时，标准误里多了 $S^2/2$ 这一项，两种口径出现分歧：

$$\text{Wald 型} = \frac{\hat{S}}{SE(\hat{S})} = \frac{\sqrt{n}\,\hat{S}}{\sqrt{1 + S^2/2}} \neq \sqrt{n}\,\hat{S} = \text{t 型}$$

原因是：t 检验构造分母时用的是「原假设 $\mu=0$ 下」的均值不确定性，而 Wald 的标准误允许 $\mu$ 自由取值，两者在 $\mu \neq 0$ 时不一致。**做假设检验时应当用 t 型（$\sqrt{n}\hat{S}$，服从 $t_{n-1}$）；做区间估计时用 delta method 的标准误更准确。**

---

## 三、显著性与置信区间

### 3.1 判别阈值

在 $H_0$ 下 $\sqrt{n}\hat{S} \sim t_{n-1}$。给定显著性水平 $\alpha$（单边），临界值为 $t_{1-\alpha,\,n-1}$，则「平均差分收益显著为正」的条件是：

$$\sqrt{n}\,\hat{S} > t_{1-\alpha,\,n-1} \quad \Longleftrightarrow \quad \hat{S} > \frac{t_{1-\alpha,\,n-1}}{\sqrt{n}}$$

大样本下 $t_{1-\alpha,n-1} \approx z_{1-\alpha}$：本文用单侧，5% 对应约 1.645（若误用双侧的 1.96，同样的数据会显得更不显著）。

$\alpha$ 如何理解、5% 为何是惯例、收紧 $\alpha$ 会付出什么代价，见配套篇 `docs/hypothesis-testing-basics.md`。

### 3.2 夏普比率的置信区间

由 $\sqrt{n}\hat{S} \sim t_{n-1}$ 反解，中心 $1-\alpha$ 置信区间为：

$$\hat{S} \pm \frac{t_{1-\alpha/2,\,n-1}}{\sqrt{n}}$$

区间是**双侧**的（回答「值落在哪」），与上面的单侧检验不矛盾——两者回答的问题不同。更精确的区间要用非中心 t 分布反解非中心参数 $\delta$，再换算 $S = \delta/\sqrt{n}$（当要求区间不包含偏差影响时）。

### 3.3 数值例子：为什么需要长样本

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

## 四、实务中的修正与注意事项

以上推导都建立在「iid + 正态」的理想假设上。真实收益数据会违反这些假设，需注意：

1. **非正态与厚尾**。若收益不服从正态但 iid 且方差有限，由中心极限定理，$\bar{D}$ 渐近正态，$\sqrt{n}\hat{S}$ 渐近服从标准正态，大样本下结论近似成立；小样本下尾部偏厚会让 p 值偏低，高估显著性。
2. **自相关与异方差**。这是最需要警惕的。若收益存在序列相关或波动率聚集，普通标准误 $s_D/\sqrt{n}$ 不再正确，核心恒等式 $t = \sqrt{n}\hat{S}$ 虽仍是代数事实，但**据此得到的 p 值不再有效**。此时应改用 Newey–West（HAC）标准误，正确的 t 统计量变为 $\hat{S}/SE_{\text{HAC}}$，其中 $SE_{\text{HAC}}$ 纳入了自协方差项，一般不再等于 $1/\sqrt{n}$，于是 $t \neq \sqrt{n}\hat{S}$。
3. **自由度的处理**。严格用 $n-1$；当 $n$ 很大（如上千个交易日）时 t 分布与标准正态几乎重合，用 $z$ 近似即可，误差可忽略。
4. **基准口径必须一致**。若基准取无风险利率（即把差分收益算成超额收益），日频要减的是日无风险利率 $R_f^{\text{daily}} = (1+R_f^{\text{annual}})^{1/252}-1$，不能把年化无风险利率直接减到日收益上；若基准取市场指数，则要保证基准与基金在同一频率、同一复权口径上。夏普和 t 检验必须用同一条差分序列。
5. **多重检验与数据挖掘偏差**。如果试了很多策略、挑出夏普最高的那个，它的 t 值会因为选择偏差而系统性偏大，此时单个 t 检验的 p 值失效，需要做多重比较校正（如 Bonferroni、White's Reality Check、逐步法等）。
6. **显著为正不等于长期稳定盈利**。本文的检验只回答一个问题：平均差分收益是否可能小于等于 0。即使不引入任何额外摩擦，这件事与「长期稳定盈利」之间仍隔着三层：

   - 检验的对象是**样本均值**，它不保证**未来**的期望仍为正——分布一旦随时间漂移，iid 前提就不再成立，检验结论随之失效；
   - 它只管**一阶矩**：期望为正不代表路径平滑，波动大时长期正期望同样可能伴随长时间的回撤与连续亏损；
   - 「稳定」要求每一段都赚，而期望为正只意味着**平均而言**赚——任意有限窗口都可能为负。

   所以准确的结论是：**显著为正 ⇒ 有证据支持差分收益的期望大于 0**；再往后一步（长期稳定盈利）需要检验之外的信息。反过来也不成立：不显著只表示「证据不足以否定 0」，样本短、波动大时真实的期望收益为正也可能查不出来（功效不足）。

---

## 五、结论速查

| 场景 | 关系式 | 说明 |
|---|---|---|
| 样本期数 $n$ | $t = \sqrt{n}\,\hat{S}$ | 纯代数恒等式，无条件成立 |
| $H_0: S=0$ 下分布 | $\sqrt{n}\hat{S}\sim t_{n-1}$ | 自由度 $n-1$ |
| 一般分布 | $\sqrt{n}\hat{S}\sim t_{n-1}(\delta=\sqrt{n}S)$ | 非中心 t 分布 |
| 夏普标准误 | $SE(\hat{S})=\sqrt{(1+S^2/2)/n}$ | $S=0$ 时退化为 $1/\sqrt{n}$ |
| 显著性阈值 | $\hat{S} > t_{\text{crit}}/\sqrt{n}$ | 大样本 $t_{\text{crit}}\approx 1.645$（单边 5%） |
| 显著为正说明了什么 | $E[D_t] > 0$ 有证据支持 | 不等于长期稳定盈利（路径与分布漂移不在检验内） |

**一句话总结**：夏普比率和 t 值是同一个东西的两种标度——t 值是把夏普按「样本量平方根」放大后的统计量，因此检验「夏普是否显著为正」等价于检验「平均差分收益的期望是否显著大于 0」，而样本量 $n$ 决定了两者之间的换算比例。显著性只说到这里；「长期稳定盈利」还需要回答路径波动与分布是否漂移，那不在 t 检验的射程内。

**姊妹篇**：年化换算 $\hat{S}_a=\sqrt{P}\,\hat{S}$ 与 $t=\hat{S}_a\sqrt{T}$ 的完整推导见 `docs/sharpe-annualize.md`；$\alpha$、$\beta$ 的定义、收益分解与显著性检验见 `docs/alpha-beta.md`。

---

## 参考文献

### [1] Lo (2002)

Lo, Andrew W. “The Statistics of Sharpe Ratios.” *Financial Analysts Journal*, 2002, 58(4): 36–52. DOI: [10.2469/faj.v58.n4.2453](https://doi.org/10.2469/faj.v58.n4.2453)。本文第 1.3 节的小样本上偏与第 2.1 节的夏普标准误（delta method）依据此文。

<!-- math-vars-ok: T,alpha,beta -->
