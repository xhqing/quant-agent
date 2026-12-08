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

# 深色主题
BG = "#0d1117"          # 画布与坐标区底色
FG = "#e6edf3"          # 主文字
MUTED = "#8b949e"       # 次要文字
GRID = "#30363d"        # 网格
SPINE = "#484f58"       # 轴线
BAND = "#f85149"        # 拒绝域 */
plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "savefig.facecolor": BG,
    "text.color": FG,
    "axes.labelcolor": FG,
    "axes.edgecolor": SPINE,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "grid.color": GRID,
    "font.size": 10,
})

df = 99                  # 自由度 n-1，取 n=100
c = t.ppf(0.95, df)      # 单侧 5% 临界值
lams = [0.0, -0.5, -1.0, -1.5, 2.0]
labels = [r"$\mu/\sigma=0$（原假设边界）",
          r"$\mu/\sigma=-0.05$",
          r"$\mu/\sigma=-0.10$",
          r"$\mu/\sigma=-0.15$",
          r"$\mu/\sigma=+0.20$（备择为真）"]
colors = ["#58a6ff", "#3fb950", "#d29922", "#f85149", "#a371f7"]

x = np.linspace(-6, 8, 2000)
fig, ax = plt.subplots(figsize=(9.2, 5.2), dpi=200)

# 拒绝域底色
ax.axvspan(c, 8, color=BAND, alpha=0.14, lw=0, zorder=0)
ax.axvline(c, color=BAND, lw=1.6, ls="--", zorder=2)

for lam, lab, col in zip(lams, labels, colors):
    dens = nct.pdf(x, df, lam)
    tail = nct.sf(c, df, lam)
    tag = "拒绝概率" if lam <= 0 else "功效"
    ax.plot(x, dens, color=col, lw=2.0, label=f"{lab}，{tag} {tail:.1%}", zorder=3)
    # 只给 μ=0 与 μ>0 两条填面积，避免重叠
    if lam in (0.0, 2.0):
        xs = x[x >= c]
        ax.fill_between(xs, nct.pdf(xs, df, lam), color=col, alpha=0.30, zorder=1)

ax.annotate("拒绝域 $t>c$", xy=(c + 2.6, 0.055), xytext=(c + 2.6, 0.16),
            ha="center", fontsize=11, color=BAND,
            arrowprops=dict(arrowstyle="->", color=BAND, lw=1.2))
ax.text(c - 0.15, 0.315, f"$c={c:.3f}$\n（单侧 5%）", ha="right", va="center",
        fontsize=9.5, color=BAND)

ax.set_xlabel("$t$ 统计量", fontsize=11)
ax.set_ylabel("概率密度", fontsize=11)
ax.set_title("真实均值决定分布位置；拒绝域内的面积＝该 $\\mu$ 下的拒绝概率", fontsize=12.5, pad=10)
ax.set_xlim(-6, 8)
ax.set_ylim(-0.04, 0.44)
leg = ax.legend(loc="upper right", fontsize=9.2, framealpha=0.95)
leg.get_frame().set_facecolor("#161b22")
leg.get_frame().set_edgecolor(GRID)
ax.grid(alpha=0.55, lw=0.6)
ax.spines[["top", "right"]].set_visible(False)

fig.tight_layout()
fig.savefig("docs/img/rejection-probability.png", bbox_inches="tight", facecolor=fig.get_facecolor())
print("saved")
