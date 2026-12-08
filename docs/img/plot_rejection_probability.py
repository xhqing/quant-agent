"""生成 docs/img/rejection-region.png（《夏普比率与 t 检验 t 值的关系（一）》图 1）。

上panel：自由度 n-1=99、真实均值 mu <= 0 的四条非中心 t 分布，每条按「右尾留 5%」
        定出自己的临界值 c（同色虚线），右侧阴影即各自的拒绝域。
下panel：把四条拒绝域 {t > c(mu)} 画成横条，直观看出它们是单调扩张、层层嵌套的：
        mu 越负 -> c 越低 -> 拒绝域越宽，且都包含 mu=0 的那个。
真正做检验时只能用最窄的那个（mu=0 的 c=1.660），否则边界处会超 5%。

用法：python3 docs/img/plot_rejection_probability.py   （需 matplotlib + scipy）
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np
from scipy.stats import nct

for name in ("STHeiti", "PingFang SC", "Heiti SC", "Arial Unicode MS"):
    try:
        font_manager.findfont(name, fallback_to_default=False)
        plt.rcParams["font.family"] = name
        break
    except Exception:
        continue
plt.rcParams["axes.unicode_minus"] = False

BG, FG, MUTED, GRID, SPINE = "#0d1117", "#e6edf3", "#8b949e", "#30363d", "#484f58"
plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "text.color": FG, "axes.labelcolor": FG, "axes.edgecolor": SPINE,
    "xtick.color": MUTED, "ytick.color": MUTED, "grid.color": GRID, "font.size": 10,
})

df, alpha = 99, 0.05
lams = [0.0, -0.5, -1.0, -1.5]
labels = [r"$\mu/\sigma=0$", r"$\mu/\sigma=-0.05$", r"$\mu/\sigma=-0.10$", r"$\mu/\sigma=-0.15$"]
colors = ["#58a6ff", "#3fb950", "#d29922", "#f85149"]
xmax = 8

fig, (ax, axb) = plt.subplots(
    2, 1, figsize=(9.4, 6.6), dpi=200,
    gridspec_kw={"height_ratios": [3.4, 1.0], "hspace": 0.12},
)

# ---------- 上：密度 + 各自的 5% 临界值 + 拒绝域阴影 ----------
x = np.linspace(-6, xmax, 2000)
for lam, lab, col in zip(lams, labels, colors):
    dens = nct.pdf(x, df, lam)
    c = nct.ppf(1 - alpha, df, lam)
    ax.plot(x, dens, color=col, lw=2.0, zorder=3, label=f"{lab}，$c={c:.3f}$")
    mask = x >= c
    ax.fill_between(x[mask], nct.pdf(x[mask], df, lam), color=col, alpha=0.12, zorder=1)
    ax.axvline(c, color=col, lw=1.2, ls="--", zorder=2)

ax.set_ylabel("概率密度", fontsize=11)
ax.set_title("每条分布各留 5% 右尾：$\\mu$ 越负，临界值 $c$ 越低", fontsize=12.5, pad=10)
ax.set_xlim(-6, xmax)
ax.set_ylim(0, 0.45)
ax.grid(alpha=0.5, lw=0.6)
ax.spines[["top", "right"]].set_visible(False)
leg = ax.legend(loc="upper left", fontsize=9.2, framealpha=0.95)
leg.get_frame().set_facecolor("#161b22")
leg.get_frame().set_edgecolor(GRID)

# ---------- 下：四条拒绝域，展示嵌套 ----------
for k, (lam, lab, col) in enumerate(zip(lams, labels, colors)):
    c = nct.ppf(1 - alpha, df, lam)
    y = len(lams) - 1 - k
    axb.hlines(y, c, xmax, color=col, lw=7, alpha=0.85)
    axb.text(c - 0.15, y, f"$c={c:.3f}$", ha="right", va="center", fontsize=9, color=col)

axb.set_xlim(-6, xmax)
axb.set_ylim(-0.7, len(lams) - 0.3)
axb.set_yticks(range(len(lams)))
axb.set_yticklabels(list(reversed(labels)), fontsize=9)
axb.set_xlabel("$t$ 统计量　（彩色横条＝该分布自己的拒绝域 $\\{t>c\\}$，越往下越宽、层层嵌套）", fontsize=10.5)
axb.grid(axis="x", alpha=0.5, lw=0.6)
axb.spines[["top", "right", "left"]].set_visible(False)
axb.tick_params(axis="y", length=0)


fig.savefig("docs/img/rejection-region.png", bbox_inches="tight", facecolor=fig.get_facecolor())
print("saved")
