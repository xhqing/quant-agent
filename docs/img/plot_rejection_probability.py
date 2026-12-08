"""生成 docs/img/rejection-probability.png（《夏普比率与 t 检验 t 值的关系（一）》图 1）。

画的是自由度 n-1=99、单侧 5% 的拒绝域 t>c 下，非中心 t 分布随真实均值 mu 左移的情况：
mu 越负，分布越左移，落进固定拒绝域的面积（= 拒绝概率）越小；mu=0 时恰为 5%。

用法：python3 docs/img/plot_rejection_probability.py   （需 matplotlib + scipy）
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np
from scipy.stats import t, nct

# 中文字体
for name in ("STHeiti", "PingFang SC", "Heiti SC", "Arial Unicode MS"):
    try:
        font_manager.findfont(name, fallback_to_default=False)
        plt.rcParams["font.family"] = name
        break
    except Exception:
        continue
plt.rcParams["axes.unicode_minus"] = False

df = 99                  # 自由度 n-1，取 n=100
c = t.ppf(0.95, df)      # 单侧 5% 临界值
lams = [0.0, -0.5, -1.0, -1.5]
labels = [r"$\mu/\sigma=0$（$\lambda=0$）",
          r"$\mu/\sigma=-0.05$（$\lambda=-0.5$）",
          r"$\mu/\sigma=-0.10$（$\lambda=-1$）",
          r"$\mu/\sigma=-0.15$（$\lambda=-1.5$）"]
colors = ["#1f77b4", "#2ca02c", "#ff7f0e", "#d62728"]

x = np.linspace(-6, 8, 2000)
fig, ax = plt.subplots(figsize=(9.2, 5.2), dpi=200)

# 拒绝域底色
ax.axvspan(c, 8, color="#ffd9d9", alpha=0.55, lw=0, zorder=0)
ax.axvline(c, color="#c0392b", lw=1.6, ls="--", zorder=2)

for lam, lab, col in zip(lams, labels, colors):
    dens = nct.pdf(x, df, lam)
    tail = nct.sf(c, df, lam)
    ax.plot(x, dens, color=col, lw=2.0, label=f"{lab}，拒绝概率 {tail:.1%}", zorder=3)
    # 只给 λ=0 填拒绝域面积，避免四层重叠
    if lam == 0.0:
        xs = x[x >= c]
        ax.fill_between(xs, nct.pdf(xs, df, lam), color=col, alpha=0.30, zorder=1)

ax.annotate("拒绝域 $t>c$", xy=(c + 2.6, 0.055), xytext=(c + 2.6, 0.16),
            ha="center", fontsize=11, color="#c0392b",
            arrowprops=dict(arrowstyle="->", color="#c0392b", lw=1.2))
ax.text(c - 0.15, 0.315, f"$c={c:.3f}$\n（单侧 5%）", ha="right", va="center",
        fontsize=9.5, color="#c0392b")

ax.set_xlabel("$t$ 统计量", fontsize=11)
ax.set_ylabel("概率密度", fontsize=11)
ax.set_title("真实均值越负，分布越左移，落进固定拒绝域的面积越小", fontsize=12.5, pad=10)
ax.set_xlim(-6, 8)
ax.set_ylim(-0.04, 0.44)
ax.legend(loc="upper right", fontsize=9.2, framealpha=0.95)
ax.grid(alpha=0.18, lw=0.6)
ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout()
fig.savefig("docs/img/rejection-probability.png", bbox_inches="tight")
print("saved")
