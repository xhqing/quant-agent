# 夏普比率与 t 检验 t 值的关系：完整推导

## 一、符号与口径约定

先把所有量和口径固定下来，否则后面所有恒等式都会因为定义不一致而失效。

设有一期收益序列 $R_1, R_2, \ldots, R_n$，共 $n$ 期（例如 $n$ 个交易日、$n$ 个月）。设每期无风险利率为 $R_f$，定义**超额收益序列**：

$$X_t = R_t - R_f,\qquad t = 1, 2, \ldots, n$$

样本均值与样本标准差（分母取 $n-1$，即无偏样本方差）：

$$\bar{X} = \frac{1}{n}\sum_{t=1}^{n} X_t, \qquad s = \sqrt{\frac{1}{n-1}\sum_{t=1}^{n}(X_t - \bar{X})^2}$$

**样本夏普比率**定义为：

$$\hat{S} = \frac{\bar{X}}{s}$$

这里有三个容易混淆的口径，先说明：

1. **必须用超额收益**。夏普比率的分子是相对无风险利率的超额收益，t 检验的原假设也要针对同一个超额收益序列，两者口径一致才能对上。
2. **样本标准差用 $n-1$ 还是 $n$**。主流用 $n-1$。本文的恒等式只在分子分母使用同一个 $\bar{X}$ 和同一个 $s$ 时严格成立。
3. **年化与非年化**。上面的 $\hat{S}$ 是「每期」夏普。若一年有 $P$ 期（日频 $P=252$，月频 $P=12$，周频 $P=52$），年化夏普为：

$$\hat{S}_a = \sqrt{P}\cdot\hat{S}$$

这个 $\sqrt{P}$ 缩放严格成立的前提是各期收益近似独立同分布；存在强自相关时它只是近似。

---

## 二、核心恒等式：$t = \sqrt{n}\,\hat{S}$

### 2.1 检验什么

考虑对「平均超额收益是否为零」做单样本 t 检验：

$$H_0: \mu = 0 \qquad \text{vs} \qquad H_1: \mu \neq 0\ (\text{或}\ \mu > 0)$$

其中 $\mu = E[X_t]$ 是超额收益的总体均值。注意 $\mu = 0$ 等价于总体夏普 $S = \mu/\sigma = 0$（假设 $\sigma>0$）。

t 统计量的定义是「估计值减去原假设值，再除以估计值的标准误」：

$$t = \frac{\bar{X} - \mu_0}{s/\sqrt{n}}$$

代入 $\mu_0 = 0$：

$$t = \frac{\bar{X}}{s/\sqrt{n}}$$

### 2.2 代数推导

把分母里的 $\sqrt{n}$ 翻上去：

$$t = \frac{\bar{X}}{s/\sqrt{n}} = \frac{\bar{X}\sqrt{n}}{s} = \sqrt{n}\cdot\frac{\bar{X}}{s}$$

而 $\dfrac{\bar{X}}{s}$ 正是样本夏普 $\hat{S}$，于是得到**核心恒等式**：

$$\boxed{\,t = \sqrt{n}\,\hat{S}\,} \qquad \Longleftrightarrow \qquad \boxed{\,\hat{S} = \frac{t}{\sqrt{n}}\,}$$

**一句话解释**：t 统计量衡量「均值偏离 0 有多少个标准误」，夏普比率衡量「均值是波动率的多少倍」，而均值的标准误恰好等于 $s/\sqrt{n}$，两者只差一个 $\sqrt{n}$ 的缩放因子。

### 2.3 年化版本

把 $\hat{S} = \hat{S}_a/\sqrt{P}$ 代入 $t = \sqrt{n}\hat{S}$：

$$t = \sqrt{n}\cdot\frac{\hat{S}_a}{\sqrt{P}} = \hat{S}_a\sqrt{\frac{n}{P}}$$

令 $T = n/P$ 为样本覆盖的**年数**（例如 $n=1260$ 个交易日、$P=252$，则 $T=5$ 年），得到实务中最常用的形式：

$$\boxed{\,t = \hat{S}_a\sqrt{T}\,} \qquad \Longleftrightarrow \qquad \boxed{\,\hat{S}_a = \frac{t}{\sqrt{T}}\,}$$

这个式子非常有直觉：**年化夏普乘以样本年数的平方根，就是检验平均超额收益显著性的 t 值**。它直接解释了为什么「高夏普」需要长时间才能被统计验证——后面第五节会用数值说明。

---

## 三、分布层面的联系：$\sqrt{n}\hat{S}$ 服从什么分布

上一节是纯代数恒等式，不依赖任何分布假设。这一节回答：这个 $t$（也就是 $\sqrt{n}\hat{S}$）在统计上服从什么分布，从而能给出 p 值和置信区间。

### 3.1 原假设下：中心 t 分布

假设 $X_t \stackrel{\text{iid}}{\sim} N(\mu, \sigma^2)$。正态样本有两个经典结论：

1. 样本均值：$\bar{X} \sim N\!\left(\mu, \dfrac{\sigma^2}{n}\right)$，标准化后 $\dfrac{\sqrt{n}(\bar{X}-\mu)}{\sigma} \sim N(0,1)$。
2. 样本方差：$\dfrac{(n-1)s^2}{\sigma^2} \sim \chi^2_{n-1}$。
3. 正态样本下 $\bar{X}$ 与 $s^2$ **相互独立**。

在 $H_0: \mu = 0$ 下，把 t 统计量改写为标准正态除以卡方根式：

$$t = \frac{\bar{X}}{s/\sqrt{n}} = \frac{\dfrac{\sqrt{n}\bar{X}}{\sigma}}{\sqrt{\dfrac{(n-1)s^2/\sigma^2}{n-1}}}$$

- 分子 $Y = \dfrac{\sqrt{n}\bar{X}}{\sigma} \sim N(0,1)$（因为 $\mu=0$）。
- 分母 $W = \sqrt{\dfrac{\chi^2_{n-1}}{n-1}}$。
- $Y$ 与 $W$ 独立。

按 t 分布的定义，$Y/W \sim t_{n-1}$。因此：

$$\boxed{\ \sqrt{n}\,\hat{S} \sim t_{n-1}\quad (\text{在 } H_0: S = 0 \text{ 下})\ }$$

自由度是 $n-1$，因为估计 $\bar{X}$ 时用掉了一个自由度（分母的 $s^2$ 基于离差 $X_t-\bar{X}$）。

### 3.2 一般情形：非中心 t 分布

若真实均值 $\mu \neq 0$，定义**总体夏普** $S = \mu/\sigma$。此时分子不再是中心正态：

$$Y = \frac{\sqrt{n}\bar{X}}{\sigma} \sim N\!\left(\frac{\sqrt{n}\mu}{\sigma},\, 1\right) = N\!\left(\sqrt{n}\,S,\, 1\right)$$

分母 $W$ 的分布不变（仍是 $\sqrt{\chi^2_{n-1}/(n-1)}$），且与 $Y$ 独立。于是：

$$\boxed{\ \sqrt{n}\,\hat{S} \sim t_{n-1}\bigl(\delta = \sqrt{n}\,S\bigr)\ }$$

即服从**自由度为 $n-1$、非中心参数 $\delta = \sqrt{n}S$ 的非中心 t 分布**。当 $S=0$ 时 $\delta=0$，退化为上一节的中心 t 分布。

这个结论说明：样本夏普 $\hat{S}$ 的分布完全由真实夏普 $S$ 和样本量 $n$ 决定，这正是「用夏普做统计推断」的理论基础。

### 3.3 一个必须知道的偏差

虽然 $\hat{S}$ 是 $S$ 的一致性估计，但在小样本下它是**有偏**的：当 $S \neq 0$ 时，$E[\hat{S}]$ 通常略大于 $S$（向上偏差），且样本量越小、真实夏普越高，偏差越明显。这是因为非中心 t 分布的期望不是简单的 $\delta/\sqrt{n}$ 关系。实务中比较不同期限的策略时，这个偏差会导致「短样本高夏普」被系统性高估，需要做偏差校正（经典讨论见本文末尾文献）。

---

## 四、从标准误视角看等价性：$\hat{S}/SE(\hat{S}) = t$

这是理解两者关系的第二个角度，也能解释「为什么有时候 $t \neq \sqrt{n}\hat{S}$」。

### 4.1 夏普比率的标准误（delta method 推导）

在 iid 正态假设下，样本夏普 $\hat{S}$ 的渐近方差有一个经典结果。下面给出完整推导。

记一阶、二阶原点矩 $\mu_1 = E[X]$，$\mu_2 = E[X^2]$，$\sigma^2 = \mu_2 - \mu_1^2$。样本矩为：

$$m_1 = \bar{X} = \frac{1}{n}\sum_t X_t, \qquad m_2 = \frac{1}{n}\sum_t X_t^2$$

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

在 $H_0$ 下 $\sqrt{n}\hat{S} \sim t_{n-1}$。给定显著性水平 $\alpha$（单边），临界值为 $t_{1-\alpha,\,n-1}$，则「平均超额收益显著为正」的条件是：

$$\sqrt{n}\,\hat{S} > t_{1-\alpha,\,n-1} \quad \Longleftrightarrow \quad \hat{S} > \frac{t_{1-\alpha,\,n-1}}{\sqrt{n}}$$

年化形式为：

$$\hat{S}_a > \frac{t_{1-\alpha,\,n-1}}{\sqrt{T}}$$

大样本下 $t_{1-\alpha,n-1} \approx z_{1-\alpha}$：单边 5% 对应约 1.645，双边 5% 对应约 1.96。

### 5.2 夏普比率的置信区间

由 $\sqrt{n}\hat{S} \sim t_{n-1}$ 反解，中心 $1-\alpha$ 置信区间为：

$$\hat{S} \pm \frac{t_{1-\alpha/2,\,n-1}}{\sqrt{n}}$$

更精确的区间要用非中心 t 分布反解非中心参数 $\delta$，再换算 $S = \delta/\sqrt{n}$（当要求区间不包含偏差影响时）。

### 5.3 数值例子：为什么需要长样本

取单边 5% 临界值 $t \approx 1.645$（大样本近似正态），用 $\hat{S}_a \cdot \sqrt{T} \geq 1.645$ 反推所需年化夏普：

| 样本年数 $T$ | 达到显著所需年化夏普 $\hat{S}_a = 1.645/\sqrt{T}$ |
|---|---|
| 1 年 | 1.645 |
| 3 年 | 0.950 |
| 5 年 | 0.736 |
| 10 年 | 0.520 |

再看一个正向例子：某策略年化夏普 1.0，运行 5 年，则 $t = 1.0\times\sqrt{5} \approx 2.236$，双边 p 值约 0.025（自由度约 1259，近似正态），显著。但如果它只运行了 1 年，$t = 1.0\times\sqrt{1} = 1.0$，双边 p 值约 0.32，完全不显著。

**结论**：同样是 1.0 的年化夏普，样本越长，t 值越大、越容易被统计确认；短时间的高夏普很可能只是噪声。这正是「夏普必须与样本长度一起报告」的数学原因。

---

## 六、实务中的修正与注意事项

以上推导都建立在「iid + 正态」的理想假设上。真实收益数据会违反这些假设，需注意：

1. **非正态与厚尾**。若收益不服从正态但 iid 且方差有限，由中心极限定理，$\bar{X}$ 渐近正态，$\sqrt{n}\hat{S}$ 渐近服从标准正态，大样本下结论近似成立；小样本下尾部偏厚会让 p 值偏低，高估显著性。
2. **自相关与异方差**。这是最需要警惕的。若收益存在序列相关或波动率聚集，普通标准误 $s/\sqrt{n}$ 不再正确，核心恒等式 $t = \sqrt{n}\hat{S}$ 虽仍是代数事实，但**据此得到的 p 值不再有效**。此时应改用 Newey–West（HAC）标准误，正确的 t 统计量变为 $\hat{S}/SE_{\text{HAC}}$，其中 $SE_{\text{HAC}}$ 纳入了自协方差项，一般不再等于 $1/\sqrt{n}$，于是 $t \neq \sqrt{n}\hat{S}$。
3. **自由度的处理**。严格用 $n-1$；当 $n$ 很大（如上千个交易日）时 t 分布与标准正态几乎重合，用 $z$ 近似即可，误差可忽略。
4. **无风险利率口径必须一致**。日频超额收益要用日无风险利率 $R_f^{\text{daily}} = (1+R_f^{\text{annual}})^{1/252}-1$，不能把年化无风险利率直接减到日收益上。夏普和 t 检验必须用同一条超额收益序列。
5. **多重检验与数据挖掘偏差**。如果试了很多策略、挑出夏普最高的那个，它的 t 值会因为选择偏差而系统性偏大，此时单个 t 检验的 p 值失效，需要做多重比较校正（如 Bonferroni、White's Reality Check、逐步法等）。

---

## 七、结论速查

| 场景 | 关系式 | 说明 |
|---|---|---|
| 非年化，样本期数 $n$ | $t = \sqrt{n}\,\hat{S}$ | 纯代数恒等式，无条件成立 |
| 年化，样本 $T$ 年 | $t = \hat{S}_a\sqrt{T}$ | 最常用形式 |
| $H_0: S=0$ 下分布 | $\sqrt{n}\hat{S}\sim t_{n-1}$ | 自由度 $n-1$ |
| 一般分布 | $\sqrt{n}\hat{S}\sim t_{n-1}(\delta=\sqrt{n}S)$ | 非中心 t 分布 |
| 夏普标准误 | $SE(\hat{S})=\sqrt{(1+S^2/2)/n}$ | $S=0$ 时退化为 $1/\sqrt{n}$ |
| 显著性阈值 | $\hat{S}_a > t_{\text{crit}}/\sqrt{T}$ | 大样本 $t_{\text{crit}}\approx 1.645$（单边 5%） |

**一句话总结**：夏普比率和 t 值是同一个东西的两种标度——t 值是把夏普按「样本量平方根」放大后的统计量，因此检验「夏普是否显著不为零」等价于检验「平均超额收益是否显著不为零」，而样本年数 $T$ 决定了两者之间的换算比例。

**延伸阅读**：本文第 4.1 节的标准误公式与第 3.3 节的偏差问题，经典出处为 Andrew W. Lo, *The Statistics of Sharpe Ratios*, Financial Analysts Journal, 2002, 58(4): 36–52。
