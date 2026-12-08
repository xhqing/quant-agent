# alpha 与 beta：把收益率拆成「市场给的」与「本事赚的」

## 一、要解决的问题

看一个策略的平均收益，无法回答一个关键问题：**这些收益里，有多少只是承担市场风险换来的，有多少是真正多出来的本事？** 牛市里 β 高的组合自然赚得多，熊市里自然亏得多，这都不构成超额能力。

设组合在第 $t$ 期的收益为 $R_{i,t}$、市场（基准）同期收益为 $R_{m,t}$、同期无风险利率为 $R_{f,t}$；记回归截距为 $\alpha$、对市场的敏感度为 $\beta$、残差为 $\varepsilon_t$（假设 $E[\varepsilon_t]=0$ 且与市场超额收益不相关）。市场模型把这个问题写成一条回归：

$$R_{i,t} - R_{f,t} = \alpha + \beta\,(R_{m,t} - R_{f,t}) + \varepsilon_t$$

其中 $\beta$ 描述「跟着市场动多少」，$\alpha$ 描述「扣掉市场那部分之后还剩多少」——**这就是这条回归的两个参数**。

---

## 二、两个参数的定义

### 2.1 $\beta$：对市场的敏感度

$$\beta = \frac{\operatorname{Cov}(R_i,\,R_m)}{\operatorname{Var}(R_m)}$$

含义是**市场超额收益每变动 1 个百分点，组合超额收益平均变动 $\beta$ 个百分点**。它是组合对**系统性风险**的暴露程度：

| $\beta$ | 组合特征 |
|---|---|
| $\beta = 1$ | 与市场同涨同跌，幅度相当 |
| $\beta > 1$ | 放大市场波动（进攻型） |
| $0 < \beta < 1$ | 削弱市场波动（防御型） |
| $\beta = 0$ | 与市场无关（市场中性） |
| $\beta < 0$ | 与市场反向（对冲型） |

$\beta$ 度量的是**不可分散**的那部分风险——它换来的补偿正是市场风险溢价。$\beta$ 在 CAPM 里是核心定价参数<sup><a href="#1-sharpe-1964">[1]</a></sup>。

### 2.2 $\alpha$：回归截距

$$\alpha = E[R_i - R_f] - \beta\,E[R_m - R_f]$$

即「**组合的平均超额收益，减去它凭 $\beta$ 应得的那份市场补偿**」。$\alpha$ 为正，说明在同等市场暴露下比 CAPM 的预测多赚；为负则是少赚。Jensen (1968) 正是用这个截距来评价共同基金的业绩，「Jensen's alpha」由此得名<sup><a href="#2-jensen-1968">[2]</a></sup>。

$\alpha$ 与 $\beta$ 的分工可以一句话概括：**$\beta$ 是「借来的收益」，$\alpha$ 是「自己的收益」**。

---

## 三、收益分解

把模型逐期取期望，组合的期望超额收益被拆成两块：

$$E[R_i - R_f] = \underbrace{\alpha}_{\text{本事}} + \underbrace{\beta\,E[R_m - R_f]}_{\text{市场补偿}}$$

**数值例子**：某策略年化 $\alpha = 2\%$、$\beta = 1.2$，同期市场超额收益 $8\%$，则期望超额收益为

$$2\% + 1.2 \times 8\% = 11.6\%$$

其中 9.6 个百分点是承担 1.2 倍市场风险换来的，只有 2 个百分点是 $\alpha$。若只看 11.6% 的收益就认定「策略很强」，就把 β 的贡献误记成了本事。

---

## 四、怎么估、怎么检验

### 4.1 最小二乘估计

记 $y_t = R_{i,t} - R_{f,t}$（组合超额收益）、$x_t = R_{m,t} - R_{f,t}$（市场超额收益），样本共 $n$ 期，则

$$\hat\beta = \frac{\sum_{t=1}^{n}(x_t - \bar x)(y_t - \bar y)}{\sum_{t=1}^{n}(x_t - \bar x)^2}, \qquad \hat\alpha = \bar y - \hat\beta\,\bar x$$

### 4.2 $\alpha$ 的显著性检验

$\hat\alpha$ 是随机变量。记残差标准差的估计为 $\hat\sigma=\sqrt{\dfrac{1}{n-2}\sum_{t=1}^{n}\hat\varepsilon_t^2}$，则其标准误为

$$SE(\hat\alpha) = \hat\sigma\sqrt{\frac{1}{n} + \frac{\bar x^2}{\sum_{t=1}^{n}(x_t - \bar x)^2}}$$

在原假设 $\alpha = 0$（无超额能力）下，

$$\frac{\hat\alpha}{SE(\hat\alpha)} \sim t_{n-2}$$

自由度是 $n-2$：估计时用掉了两个参数（$\alpha$ 与 $\beta$）。**判断「有没有 alpha」看的是这个 t 值，不是 $\hat\alpha$ 的大小**——$\hat\alpha$ 再大，标准误更大就说明它只是噪声。

金融上关心的是 $\alpha>0$（正超额能力），所以用**单侧**检验：临界值为 $t_{1-\alpha,\,n-2}$（5% 约 1.645）；若检验的是负向能力（$\alpha<0$），对称地取左尾。

### 4.3 年化口径：$\alpha$ 乘 $P$，$\beta$ 不动

- $\alpha$ 是「每期」的量，年化近似 $\times P$（日频 $P=252$）；严格复利口径为 $(1+\hat\alpha)^{P}-1$，$\hat\alpha$ 较小时两者可忽略差异。
- $\beta$ 是弹性（无量纲），**不做年化**。
- $SE(\hat\alpha)$ 年化 $\times\sqrt P$。若把两者都年化后再相除，得到

$$\frac{\hat\alpha P}{SE(\hat\alpha)\,\sqrt P}=\sqrt P\cdot\frac{\hat\alpha}{SE(\hat\alpha)}$$

即年化后的比值被放大了 $\sqrt P$ 倍，它**不再服从 $t_{n-2}$**，拿去比 1.96 会系统性高估显著性。所以：**年化只用于展示，显著性检验必须在原始频率上做**。

---

## 五、常见误区

1. **把主动收益当成 alpha**。主动收益（对基准）是
 $$R_i - R_m = \alpha + (\beta - 1)(R_m - R_f) + \varepsilon$$
 只有 $\beta = 1$ 时它才与 $\alpha$ 相等；$\beta \neq 1$ 时，主动收益里还混着「$\beta$ 与 1 的差 × 市场超额收益」。
2. **用短样本估 $\alpha$**。$SE(\hat\alpha)$ 与 $1/\sqrt n$ 同阶，样本越短越不可信；年化只是把数字放大 $P$ 倍，不增加任何信息。
3. **换基准 $\alpha$ 就变**。$\alpha$ 是「相对某条基准线」的残差，基准换了结论可能翻转（CAPM 单因子与多因子模型给出的 $\alpha$ 不是同一个量）。
4. **$\alpha$ 显著 ≠ 可交易**。交易成本、容量、以及「试了很多策略挑出最好的那个」带来的多重检验偏差，都会让纸面 $\alpha$ 消失。
5. **拿 $\alpha$ 与夏普比直接比大小**。两者量纲不同：$\alpha$ 是收益差（年化百分数），夏普比是每单位波动的收益（无量纲）。

---

## 六、与夏普比 / 信息比率的关系

| 指标 | 分子 | 分母 | 对 $\beta$ 的处理 |
|---|---|---|---|
| 夏普比 | 超额收益 $E[R_i-R_f]$ | 总波动 $\sigma(R_i-R_f)$ | 不处理（$\beta$ 换来的收益也算进分子） |
| 信息比率 | 主动收益 $E[R_i-R_m]$ | 跟踪误差 $\sigma(R_i-R_m)$ | 不处理 |
| $\alpha$ | $E[R_i-R_f]-\beta E[R_m-R_f]$ | —（不是比率） | **扣除** |
| $\alpha$ 的 $t$ 值 | $\hat\alpha$ | $SE(\hat\alpha)$ | 扣除 |

三者的提问方式不同：**夏普比问「每单位波动赚多少」，信息比率问「每单位跟踪误差赚多少」，$\alpha$ 问「扣掉市场该给的那份，还多赚多少」**。

上表按行业惯例区分名称。姊妹篇 `docs/sharpe-tstat-1.md` 沿用 Sharpe 原文的用法，不论基准取什么都称夏普比——两处的数值定义相同，只是命名口径不同。

---

## 七、结论速查

| 问题 | 答案 |
|---|---|
| $\beta$ 是什么 | 对市场超额收益的敏感度，$\operatorname{Cov}(R_i,R_m)/\operatorname{Var}(R_m)$，系统性风险 |
| $\alpha$ 是什么 | 回归截距，$E[R_i-R_f]-\beta E[R_m-R_f]$，风险调整后的超额收益 |
| 分解式 | $E[R_i-R_f]=\alpha+\beta E[R_m-R_f]$ |
| 怎么检验 | $\hat\alpha/SE(\hat\alpha)\sim t_{n-2}$，在**原始频率**上做 |
| 年化口径 | $\alpha\times P$；$\beta$ 不年化；$SE\times\sqrt P$ |
| 与主动收益的关系 | 主动收益 $=\alpha+(\beta-1)(R_m-R_f)+\varepsilon$，仅 $\beta=1$ 时二者相等 |

---

## 参考文献

### [1] Sharpe (1964)

Sharpe, William F. “Capital Asset Prices: A Theory of Market Equilibrium under Conditions of Risk.” *The Journal of Finance*, 1964, 19(3): 425–442. DOI: [10.2307/2977928](https://doi.org/10.2307/2977928)。$\beta$ 作为系统性风险度量的定价理论出自此文。

### [2] Jensen (1968)

Jensen, Michael C. “The Performance of Mutual Funds in the Period 1945–1964.” *The Journal of Finance*, 1968, 23(2): 389–416. DOI: [10.1111/j.1540-6261.1968.tb00815.x](https://doi.org/10.1111/j.1540-6261.1968.tb00815.x)。以回归截距 $\alpha$ 评价基金业绩的做法出自此文。

**姊妹篇**：定义与恒等式见 `docs/sharpe-tstat-1.md`，分布与显著性见 `docs/sharpe-tstat-2.md`，年化换算见 `docs/sharpe-annualize.md`。
