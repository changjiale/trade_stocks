"""生成 learn/ 下 md 用的配图。运行：python gen_images.py
依赖：matplotlib。macOS 用系统自带 PingFang 字体。
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

FONT = "/System/Library/Fonts/PingFang.ttc"
fm.fontManager.addfont(FONT)
plt.rcParams["font.family"] = fm.FontProperties(fname=FONT).get_name()
plt.rcParams["axes.unicode_minus"] = False
OUT = os.path.dirname(os.path.abspath(__file__))

BLUE, ORANGE, RED, GREEN, GRAY, DARK = "#2f6fd6", "#e67e22", "#d63031", "#27ae60", "#8a94a6", "#2d3436"
LIGHT_BLUE, LIGHT_ORANGE, LIGHT_RED, LIGHT_GREEN, LIGHT_GRAY = "#e8f0fd", "#fdf1e3", "#fdeaea", "#e8f7ee", "#f1f3f5"


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", path)


def box(ax, x, y, w, h, text, fc, ec, fs=11, bold=False, color=DARK, r=0.3):
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                       fc=fc, ec=ec, lw=1.4)
    ax.add_patch(p)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", color=color, linespacing=1.5)


def arrow(ax, x1, y1, x2, y2, color=GRAY, lw=1.6, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=14,
                                 color=color, lw=lw, shrinkA=0, shrinkB=0, linestyle=ls))


# ---------- 01-01 股票 vs 期货 ----------
def img_stock_vs_futures():
    fig, ax = plt.subplots(figsize=(9, 5.2))
    ax.set_xlim(0, 10); ax.set_ylim(-0.7, 10); ax.axis("off")
    rows = [
        ("你拥有什么", "公司的一部分（所有权）", "一份合约（一个承诺）"),
        ("要付多少钱", "全款：155 万的股票付 155 万", "押金：155 万的敞口只交 23 万"),
        ("有没有到期日", "没有，想拿多久拿多久", "有：每月第三个周五"),
        ("盈亏怎么算", "浮盈浮亏，卖的时候才结算", "每天收盘结算，亏的钱当天扣"),
        ("会不会被强制卖出", "不会", "可用资金不够就会"),
        ("分红", "有", "没有"),
    ]
    ax.text(4.0, 9.4, "股票", ha="center", fontsize=15, fontweight="bold", color=GREEN)
    ax.text(7.9, 9.4, "股指期货（IC）", ha="center", fontsize=15, fontweight="bold", color=BLUE)
    y = 8.2
    for i, (k, a, b) in enumerate(rows):
        h = 1.15
        box(ax, 0.2, y - h, 1.9, h, k, LIGHT_GRAY, GRAY, fs=10.5, bold=True)
        box(ax, 2.2, y - h, 3.6, h, a, LIGHT_GREEN, GREEN, fs=10.5)
        box(ax, 6.0, y - h, 3.8, h, b, LIGHT_BLUE, BLUE, fs=10.5)
        y -= h + 0.25
    ax.text(5, -0.4, "同一句「涨了赚、跌了亏」，背后是两套完全不同的规则。",
            ha="center", fontsize=11, color=GRAY, style="italic")
    save(fig, "01-01-股票vs期货.png")


# ---------- 01-01 多头空头盈亏图 ----------
def img_payoff():
    K = 7771
    xs = [6500, 9000]
    fig, ax = plt.subplots(figsize=(8.5, 5))
    s = [6500, 9000]
    ax.plot(s, [(x - K) * 200 / 1e4 for x in s], color=RED, lw=2.5, label="多头（做多）：涨了赚")
    ax.plot(s, [(K - x) * 200 / 1e4 for x in s], color=BLUE, lw=2.5, label="空头（做空）：跌了赚")
    ax.axhline(0, color=DARK, lw=1)
    ax.axvline(K, color=GRAY, lw=1, ls="--")
    ax.annotate("开仓价 7771\n（盈亏平衡点）", xy=(K, 0), xytext=(6550, 7),
                fontsize=11, color=GRAY, arrowprops=dict(arrowstyle="-", color=GRAY))
    ax.text(8950, 19, "指数涨 10%（→ ≈8550）\n多头：1 手赚 ≈ 15.5 万\n空头：1 手亏 ≈ 15.5 万", fontsize=10.5, color=RED, ha="right", va="center", bbox=dict(fc="white", ec="none", alpha=0.92, pad=2))
    ax.text(8950, -19, "指数跌 10%（→ ≈6990）\n多头：1 手亏 ≈ 15.5 万\n空头：1 手赚 ≈ 15.5 万", fontsize=10.5, color=BLUE, ha="right", va="center", bbox=dict(fc="white", ec="none", alpha=0.92, pad=2))
    ax.set_ylim(-30, 32)
    ax.set_xlabel("到期时的指数点位", fontsize=11)
    ax.set_ylabel("1 手 IC 的盈亏（万元）", fontsize=11)
    ax.set_title("多头 vs 空头：同一张合约的两个方向", fontsize=13, fontweight="bold")
    ax.legend(loc="upper left", fontsize=11, frameon=False)
    ax.grid(alpha=0.25)
    ax.set_xlim(*xs)
    save(fig, "01-01-多头空头盈亏图.png")


# ---------- 01-02 合约代码与四个月份 ----------
def img_contracts():
    import datetime as dt
    fig, ax = plt.subplots(figsize=(9.5, 4.6))
    today = dt.date(2026, 9, 8)
    contracts = [("IC2609", dt.date(2026, 9, 18), "当月"),
                 ("IC2610", dt.date(2026, 10, 16), "下月"),
                 ("IC2612", dt.date(2026, 12, 18), "季月"),
                 ("IC2703", dt.date(2027, 3, 19), "季月")]
    for i, (code, exp, kind) in enumerate(contracts):
        y = len(contracts) - 1 - i
        start = today.toordinal(); end = exp.toordinal()
        ax.barh(y, end - start, left=start, height=0.5, color=BLUE if i == 0 else LIGHT_BLUE,
                edgecolor=BLUE, alpha=0.9 if i == 0 else 1)
        tx = end + 4 if i == 0 else start + 3
        ax.text(tx, y, f"{code}  ({kind})" + ("  ← 当前主力" if i == 0 else ""),
                va="center", fontsize=11, color=DARK, fontweight="bold" if i == 0 else "normal")
        ax.plot([end], [y], marker="D", color=ORANGE, ms=9)
        ax.text(end if i else tx, y + 0.45, f"到期 {exp.month}/{exp.day}\n(第三个周五)", ha="center" if i else "left", va="bottom",
                fontsize=9.5, color=ORANGE)
    ax.axvline(today.toordinal(), color=GRAY, ls="--", lw=1)
    ax.text(today.toordinal(), 4.55, "今天 2026-09-08（周二）", ha="left", fontsize=10, color=GRAY, va="center")
    ticks = [today.toordinal()] + [dt.date(2026, m, 1).toordinal() for m in (10, 11, 12)] + [dt.date(2027, m, 1).toordinal() for m in (1, 2, 3, 4)]
    ax.set_xticks(ticks)
    ax.set_xticklabels(["9/8", "10月", "11月", "12月", "1月", "2月", "3月", "4月"])
    ax.set_yticks([]); ax.set_ylim(-0.8, 4.9)
    ax.set_title("同时挂牌的 4 个合约：当月、下月、之后两个季月", fontsize=13, fontweight="bold")
    ax.spines[["top", "right", "left"]].set_visible(False)
    save(fig, "01-02-四个月份的合约.png")


# ---------- 01-02 一手名义价值 ----------
def img_notional():
    pts = [4000, 5000, 6000, 7000, 7771, 9000, 10000]
    fig, ax = plt.subplots(figsize=(8.5, 4.4))
    vals = [p * 200 / 1e4 for p in pts]
    bars = ax.bar([str(p) for p in pts], vals, color=[LIGHT_BLUE] * 7, edgecolor=BLUE)
    bars[4].set_color(BLUE)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 3, f"{v:.0f} 万", ha="center", fontsize=10.5)
    ax.text(4, vals[4] / 2, "7771 点\n= 155.4 万", ha="center", va="center", color="white", fontsize=11, fontweight="bold")
    ax.set_xlabel("中证 500 指数点位", fontsize=11)
    ax.set_ylabel("1 手 IC 的名义价值（万元）", fontsize=11)
    ax.set_title("1 手 IC = 点位 × 200 元", fontsize=13, fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.25)
    save(fig, "01-02-一手名义价值.png")


# ---------- 01-03 保证金是押金 ----------
def img_margin():
    fig, ax = plt.subplots(figsize=(9, 3.8))
    ax.set_xlim(0, 10); ax.set_ylim(-0.5, 4); ax.axis("off")
    # 上：名义
    box(ax, 0.3, 2.3, 9.4, 1.2, "你持有的敞口：1 手 IC @7771 点 = 155.4 万（这 155 万的涨跌全是你的）", LIGHT_BLUE, BLUE, fs=11.5)
    # 下：押金 vs 没掏的钱
    box(ax, 0.3, 0.5, 2.3, 1.2, "你交的押金：保证金\n≈ 23.3 万（15%）", LIGHT_ORANGE, ORANGE, fs=10.5, bold=True)
    box(ax, 2.8, 0.5, 6.9, 1.2, "你没掏的钱 ≈ 132 万\n（交易所和期货公司不会白借，\n靠「每天结算」保证它们不亏）", LIGHT_GRAY, GRAY, fs=10.5)
    arrow(ax, 1.45, 1.7, 1.45, 2.3, color=ORANGE)
    ax.text(5, 3.75, "保证金是押金，不是付款", ha="center", fontsize=13, fontweight="bold")
    ax.text(0.3, -0.25, "杠杆 = 155.4 ÷ 23.3 ≈ 6.7 倍   →   指数 +1% = 押金 +6.7%   指数 −1% = 押金 −6.7%",
            fontsize=10.5, color=RED)
    save(fig, "01-03-保证金是押金.png")


# ---------- 01-05 占用率与扛跌距离 ----------
def img_liquidation_curve():
    import numpy as np
    E, m, px = 100.0, 0.15, 155.4  # 万
    occ = np.linspace(0.5, 100, 400)
    N = (occ / 100 * E) / m
    d = (E - m * N) / (N * (1 - m)) * 100
    fig, ax = plt.subplots(figsize=(8.5, 5))
    ax.plot(occ, d, color=RED, lw=2.5)
    for n in (1, 2, 3, 4):
        o = n * px * m / E * 100
        dd = (E - n * px * m) / (n * px * (1 - m)) * 100
        ax.plot([o], [dd], "o", color=DARK, ms=7)
        ax.annotate(f"{n} 手\n占用 {o:.0f}%\n扛跌 {max(dd,0):.0f}%", xy=(o, dd), xytext=(o + 6, dd + 14 if n > 1 else dd + 18),
                    fontsize=10, color=DARK, arrowprops=dict(arrowstyle="-", color=GRAY))
    ax.axvline(50, color=BLUE, ls="--", lw=1.2)
    ax.text(51, 120, "原文建议：占用 ≤ 50%", color=BLUE, fontsize=10.5)
    ax.axhline(0, color=DARK, lw=1)
    ax.set_xlabel("保证金占用率（%）", fontsize=11)
    ax.set_ylabel("不补钱时距离追保的下跌幅度（%）", fontsize=11)
    ax.set_title("仓位越重，扛跌距离缩短得越快（100 万账户，IC @7771，15%）", fontsize=12.5, fontweight="bold")
    ax.set_xlim(0, 100); ax.set_ylim(-5, 140)
    ax.grid(alpha=0.25)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "01-05-占用率与扛跌距离.png")


# ---------- 01-04 逐日盯市流程 ----------
def img_flow():
    fig, ax = plt.subplots(figsize=(9.5, 6.2))
    ax.set_xlim(0, 10); ax.set_ylim(-0.2, 10); ax.axis("off")
    box(ax, 3.2, 8.8, 3.6, 0.9, "15:00 收盘", LIGHT_GRAY, GRAY, fs=11.5, bold=True)
    box(ax, 2.6, 7.4, 4.8, 0.9, "交易所公布当日结算价\n（最后一小时成交量加权均价）", LIGHT_BLUE, BLUE, fs=10.5)
    box(ax, 2.6, 5.9, 4.8, 1.0, "按结算价算今天的盈亏\n（结算价 − 昨结算价）× 200 × 手数", LIGHT_BLUE, BLUE, fs=10.5)
    box(ax, 2.6, 4.5, 4.8, 0.9, "盈亏当天进出账户 → 权益更新\n可用资金 = 权益 − 保证金占用", LIGHT_BLUE, BLUE, fs=10.5)
    box(ax, 2.2, 3.0, 3.6, 0.9, "可用资金 ≥ 0 ？", "#fff8dd", ORANGE, fs=11.5, bold=True)
    box(ax, 6.6, 3.05, 3.3, 0.8, "继续持仓，明天再来一遍", LIGHT_GREEN, GREEN, fs=10.5)
    box(ax, 0.3, 1.5, 3.6, 0.9, "追保：要求你在时限内补钱\n（可用资金回到 ≥ 0）", LIGHT_ORANGE, ORANGE, fs=10.5)
    box(ax, 0.3, 0.1, 3.6, 0.8, "补了 → 回到持仓；不补 → 强制平仓\n（价格、滑点、手续费都是你的）", LIGHT_RED, RED, fs=10)
    box(ax, 5.0, 0.1, 4.9, 0.8, "极端情况：连续跌停平不掉\n→ 亏损超过本金 = 穿仓", LIGHT_RED, RED, fs=10)
    arrow(ax, 5, 8.8, 5, 8.3); arrow(ax, 5, 7.4, 5, 6.9); arrow(ax, 5, 5.9, 5, 5.4); arrow(ax, 5, 4.5, 5, 3.9)
    arrow(ax, 5.8, 3.45, 6.6, 3.45, color=GREEN); ax.text(6.05, 3.65, "是", fontsize=11, color=GREEN, fontweight="bold")
    arrow(ax, 2.2, 3.3, 2.1, 2.4, color=ORANGE); ax.text(1.3, 2.95, "否", fontsize=11, color=ORANGE, fontweight="bold")
    arrow(ax, 2.1, 1.5, 2.1, 0.9, color=RED)
    arrow(ax, 3.9, 0.5, 5.0, 0.5, color=RED, ls="--")
    save(fig, "01-04-逐日盯市流程.png")


# ---------- 01-04 账户三个数 ----------
def img_three_numbers():
    px0 = 7771
    settles = [7771, 7700, 7600, 7400, 7100, 6800, 6400, 6100, 6000]
    E, m, n = 100.0, 0.15, 2
    eq, mg, av = [], [], []
    e = E
    prev = px0
    for s in settles:
        e = e - (prev - s) * 200 * n / 1e4
        prev = s
        eq.append(e); mg.append(s * 200 * n * m / 1e4); av.append(e - s * 200 * n * m / 1e4)
    labels = [f"D{i}\n{s}" for i, s in enumerate(settles)]
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    x = range(len(settles))
    ax.bar(x, mg, color=ORANGE, label="保证金占用（押住，不能动）", width=0.65)
    ax.bar(x, av, bottom=mg, color=GREEN, label="可用资金（缓冲垫）", width=0.65)
    for i, (e_, a_) in enumerate(zip(eq, av)):
        ax.text(i, max(e_, 0) + 2, f"权益 {e_:.0f}", ha="center", fontsize=9.5, color=DARK)
        if a_ < 0:
            ax.text(i, mg[i] + 14, f"可用 {a_:.0f}\n← 追保!", ha="center", fontsize=9.5, color=RED, fontweight="bold")
    ax.set_xticks(list(x)); ax.set_xticklabels(labels, fontsize=9)
    ax.set_xlabel("交易日 / 当日结算价", fontsize=11)
    ax.set_ylabel("万元", fontsize=11)
    ax.set_title("指数一路跌：权益怎么被吃掉、可用资金怎么变负（100 万，2 手，15%）", fontsize=12.5, fontweight="bold")
    ax.legend(loc="lower left", fontsize=10, frameon=False)
    ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", alpha=0.25); ax.set_ylim(0, 125)
    save(fig, "01-04-账户三个数.png")


# ---------- 01-05 手续费对比 ----------
def img_fees():
    fig, ax = plt.subplots(figsize=(9, 4))
    names = ["开仓", "平昨仓\n(隔日才平)", "平今仓\n(当天开当天平)"]
    vals = [36, 36, 356]
    bars = ax.barh(names[::-1], vals[::-1], color=[RED, BLUE, BLUE], height=0.55)
    for b, v in zip(bars, vals[::-1]):
        ax.text(v + 6, b.get_y() + b.get_height() / 2, f"≈ {v} 元", va="center", fontsize=11)
    # 价差
    ax.barh(["买卖价差\n(0.2–2 点)"], [400 - 40], left=[40], color=LIGHT_ORANGE, edgecolor=ORANGE, height=0.55)
    ax.text(410, 0, "≈ 40–400 元（波动大时更宽）", va="center", fontsize=11, color=ORANGE)
    ax.set_xlabel("1 手 IC（成交额 ≈ 155 万）的成本（元）", fontsize=11)
    ax.set_title("一次进出要花多少钱：平今是开仓的 10 倍，价差比手续费更贵", fontsize=12.5, fontweight="bold")
    ax.set_xlim(0, 560); ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="x", alpha=0.25)
    save(fig, "01-06-手续费对比.png")


# ================= 第二批：按审稿意见补的图 =================

def img_index_and_tracking():
    fig, ax = plt.subplots(figsize=(9.5, 5))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    box(ax, 1.2, 7.6, 7.6, 1.6, "中证 500 指数\n= 沪深两市里市值排在沪深 300 之后、又靠前的 500 只股票\n按市值加权算出来的一个数（叫「点位」）", LIGHT_GRAY, GRAY, fs=11)
    box(ax, 0.3, 3.2, 4.4, 2.2, "500ETF\n一只像股票一样买卖的基金，全款买入\n涨跌基本跟随中证 500，成分股分红你能拿到\n没有到期日，不会被强平", LIGHT_GREEN, GREEN, fs=10.5)
    box(ax, 5.3, 3.2, 4.4, 2.2, "IC 股指期货\n一张合约，只交押金（保证金）\n到期时按中证 500 的结算价现金结算\n有到期日，会被追保、强平", LIGHT_BLUE, BLUE, fs=10.5)
    arrow(ax, 3.5, 7.6, 2.5, 5.4, color=GREEN); arrow(ax, 6.5, 7.6, 7.5, 5.4, color=BLUE)
    ax.text(2.5, 6.5, "跟踪", color=GREEN, fontsize=10.5); ax.text(7.5, 6.5, "跟踪", color=BLUE, fontsize=10.5)
    box(ax, 1.0, 0.3, 8.0, 1.6, "两者跟着同一个指数走，但价格不是同一个数：\nETF 价格 ≈ 指数 ÷ 1000 左右；IC 的价格是「指数点位 + 一个差」\n这个差就是后面的「基差」——滚 IC 全部故事的起点", "#fff8dd", ORANGE, fs=11)
    ax.set_title("同一个指数，两种可以买到它的东西", fontsize=13, fontweight="bold", pad=10)
    save(fig, "00-指数与两种跟踪方式.png")


def img_open_close_timeline():
    fig, ax = plt.subplots(figsize=(9.5, 5.6))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    # 2x2
    ax.text(0.3, 9.3, "四个按钮怎么配对", fontsize=12, fontweight="bold")
    box(ax, 0.3, 7.6, 2.2, 1.2, "想做多\n（看涨）", LIGHT_RED, RED, fs=11, bold=True)
    box(ax, 2.8, 7.6, 3.2, 1.2, "买入开仓\n（建立「承诺买入」）", LIGHT_BLUE, BLUE, fs=10.5)
    box(ax, 6.5, 7.6, 3.2, 1.2, "卖出平仓\n（用「承诺卖出」抵消）", LIGHT_BLUE, BLUE, fs=10.5)
    arrow(ax, 2.5, 8.2, 2.8, 8.2, color=BLUE); arrow(ax, 6.0, 8.2, 6.5, 8.2, color=BLUE)
    box(ax, 0.3, 5.9, 2.2, 1.2, "想做空\n（看跌）", LIGHT_BLUE, BLUE, fs=11, bold=True)
    box(ax, 2.8, 5.9, 3.2, 1.2, "卖出开仓\n（建立「承诺卖出」）", LIGHT_BLUE, BLUE, fs=10.5)
    box(ax, 6.5, 5.9, 3.2, 1.2, "买入平仓\n（用「承诺买入」抵消）", LIGHT_BLUE, BLUE, fs=10.5)
    arrow(ax, 2.5, 6.5, 2.8, 6.5, color=BLUE); arrow(ax, 6.0, 6.5, 6.5, 6.5, color=BLUE)
    # timeline
    ax.text(0.3, 4.6, "一个完整的多头交易", fontsize=12, fontweight="bold")
    ax.plot([0.5, 9.5], [2.6, 2.6], color=GRAY, lw=2)
    ax.plot([2.0], [2.6], "o", color=GREEN, ms=12); ax.plot([7.5], [2.6], "o", color=RED, ms=12)
    ax.text(2.0, 3.3, "周一 10:00\n买入开仓 1 手 @7700\n→ 持仓：1 手多头", ha="center", fontsize=10.5)
    ax.text(7.5, 3.3, "周三 14:00\n卖出平仓 1 手 @7720\n→ 持仓：0", ha="center", fontsize=10.5)
    ax.annotate("", xy=(7.3, 2.0), xytext=(2.2, 2.0), arrowprops=dict(arrowstyle="<->", color=GRAY))
    ax.text(4.75, 1.5, "持有 2 天（期间每天结算，见 04）", ha="center", fontsize=10, color=GRAY)
    box(ax, 1.6, 0.1, 6.8, 0.9, "盈亏 = (7720 − 7700) × 200 元/点 × 1 手 = +4,000 元（未扣手续费）", LIGHT_GREEN, GREEN, fs=10.5)
    save(fig, "01-01-开仓平仓时间线.png")


def img_quote_card():
    fig, ax = plt.subplots(figsize=(9.5, 5.6))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    # card
    card = FancyBboxPatch((0.3, 0.4), 5.6, 9.0, boxstyle="round,pad=0,rounding_size=0.3", fc="white", ec=DARK, lw=1.6)
    ax.add_patch(card)
    ax.text(0.6, 8.8, "IC2612", fontsize=16, fontweight="bold"); ax.text(2.3, 8.85, "中证500股指期货 · 2026年12月到期", fontsize=10, color=GRAY, va="center")
    rows = [("最新价", "7760.0", RED), ("买一", "7759.8", GREEN), ("卖一", "7760.0", RED),
            ("今开 / 昨结算", "7740.0 / 7733.0", DARK), ("最高 / 最低", "7765.0 / 7735.0", DARK),
            ("成交量 / 持仓量", "85,210 / 156,800", DARK), ("涨跌（vs 昨结算）", "+27.0  (+0.35%)", RED)]
    y = 7.9
    for k, v, c in rows:
        ax.text(0.7, y, k, fontsize=10.5, color=GRAY); ax.text(3.2, y, v, fontsize=11.5, color=c, fontweight="bold" if k in ("最新价", "买一", "卖一") else "normal")
        y -= 1.05
    # callouts
    box(ax, 6.1, 8.0, 3.8, 1.3, "合约代码：IC + 到期年月\n2612 = 2026 年 12 月", LIGHT_BLUE, BLUE, fs=9.5)
    box(ax, 6.1, 6.3, 3.8, 1.4, "最新价 = 最后一笔成交价\n买一/卖一 = 现在最想买 / 最想卖的价格\n两者之差叫「价差」", LIGHT_GREEN, GREEN, fs=9.5)
    box(ax, 6.1, 4.6, 3.8, 1.4, "昨结算 = 昨天收盘后交易所算的结算价\n今天涨跌幅、涨跌停以它为基准\n它不是昨天的收盘价", LIGHT_ORANGE, ORANGE, fs=9.5)
    box(ax, 6.1, 2.8, 3.8, 1.5, "成交量 / 持仓量最大的合约 = 主力合约\n新手只在主力合约上交易\n（点差最小、最容易成交）", LIGHT_GRAY, GRAY, fs=9.5)
    box(ax, 6.1, 1.0, 3.8, 1.5, "1 点 = 200 元；最小跳动 0.2 点 = 40 元\n7760 点 × 200 = 155.2 万 = 1 手名义价值", "#fff8dd", ORANGE, fs=9.5)
    save(fig, "01-02-行情卡片.png")


def img_two_layer_margin():
    fig, ax = plt.subplots(figsize=(9, 4.2))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    box(ax, 0.4, 6.3, 9.2, 1.6, "你实际交的：期货公司保证金 15%（≈ 23.3 万 / 手）\n← App 上「保证金占用」显示的就是这个数", LIGHT_ORANGE, ORANGE, fs=11, bold=False)
    box(ax, 0.4, 4.2, 4.4, 1.6, "交易所保证金 12%（≈ 18.6 万）\n交易所对期货公司的底线", LIGHT_BLUE, BLUE, fs=10.5)
    box(ax, 5.2, 4.2, 4.4, 1.6, "公司加收的 3%（≈ 4.7 万）\n= 公司自己的缓冲垫", LIGHT_GRAY, GRAY, fs=10.5)
    ax.text(5.0, 3.6, "15% = 12% + 3%", ha="center", fontsize=10.5, color=GRAY)
    box(ax, 0.4, 1.2, 9.2, 1.8, "对你的影响：公司按 15% 算占用，你的可用资金会比「只按 12% 算」更早变负\n→ 你会更早被追保。这不是坑你，是公司为了不让自己替你垫钱。\n所以：开户前问清「贵司保证金比例、追保线、强平线」三个数。", "#fff8dd", ORANGE, fs=10.5)
    ax.set_title("两层保证金：你面对的是公司，不是交易所", fontsize=13, fontweight="bold")
    save(fig, "01-03-两层保证金.png")


def img_available_vs_drop():
    import numpy as np
    E, m, px = 100.0, 0.15, 155.4
    d = np.linspace(0, 0.25, 200)
    fig, ax = plt.subplots(figsize=(8.5, 5))
    for n, c in ((4, RED), (2, BLUE), (1, GREEN)):
        N = n * px
        av = E - N * d - m * N * (1 - d)
        ax.plot(d * 100, av, color=c, lw=2.5, label=f"{n} 手（占用 {n*px*m/E*100:.0f}%）")
        z = (E - m * N) / (N * (1 - m))
        if 0 < z < 0.25:
            ax.plot([z * 100], [0], "o", color=c, ms=8)
            ax.annotate(f"跌 {z*100:.0f}% 可用归零", xy=(z * 100, 0), xytext=(z * 100 + 2, 10 if n == 4 else 6 if n == 2 else 10),
                        fontsize=10, color=c, arrowprops=dict(arrowstyle="-", color=c))
    ax.axhline(0, color=DARK, lw=1)
    ax.set_xlabel("指数从开仓价下跌的幅度（%）", fontsize=11)
    ax.set_ylabel("可用资金（万元）", fontsize=11)
    ax.set_title("同样是 100 万，仓位不同，缓冲垫耗尽的速度天差地别", fontsize=12.5, fontweight="bold")
    ax.legend(fontsize=10.5, frameon=False, loc="center right"); ax.grid(alpha=0.25)
    ax.set_ylim(-15, 85); ax.set_xlim(0, 25); ax.spines[["top", "right"]].set_visible(False)
    save(fig, "01-05-可用资金随跌幅.png")


def img_limit_down():
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    box(ax, 1.0, 6.3, 8.0, 1.6, "某个合约的盘口（正常日子）\n卖一 7760.0（120 手）   ‖   买一 7759.8（90 手）", LIGHT_GREEN, GREEN, fs=11)
    box(ax, 1.0, 3.3, 8.0, 2.3, "跌停那天的盘口\n卖一 6990.0（跌停价）—— 挂着 12,000 手等着卖\n买一 —— 空，没有人愿意买", LIGHT_RED, RED, fs=11)
    box(ax, 1.0, 0.4, 8.0, 2.3, "期货公司想替你平仓 = 替你卖出。可是没有买单，卖出排不上队。\n价格锁死在跌停价，你的亏损按这个价算，明天可能继续跌停……\n权益跌到负数 = 不只亏光押金，还欠公司钱（穿仓）。", "#fff8dd", ORANGE, fs=10.5)
    save(fig, "01-05-跌停盘口.png")


def img_bid_ask():
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.text(5, 9.5, "盘口（你 App 右侧那几行数字）", ha="center", fontsize=12.5, fontweight="bold")
    rows = [("卖二", "7771.0", "300", 7.3, LIGHT_RED, RED), ("卖一", "7770.8", "120", 5.9, LIGHT_RED, RED),
            ("买一", "7770.6", "90", 3.3, LIGHT_GREEN, GREEN), ("买二", "7770.4", "250", 1.9, LIGHT_GREEN, GREEN)]
    for k, p_, q, y, fc, ec in rows:
        box(ax, 1.5, y, 2.0, 1.1, k, fc, ec, fs=11)
        box(ax, 3.7, y, 2.2, 1.1, p_, fc, ec, fs=12, bold=True)
        box(ax, 6.1, y, 2.2, 1.1, q + " 手", fc, ec, fs=11)
    ax.annotate("", xy=(4.8, 5.9), xytext=(4.8, 4.4), arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=2))
    ax.text(5.1, 5.15, "价差 0.2 点 = 40 元/手", fontsize=10.5, color=ORANGE, fontweight="bold", va="center")
    ax.text(1.5, 5.15, "卖一价 − 买一价", fontsize=10, color=ORANGE, va="center")
    box(ax, 0.5, 0.2, 4.3, 1.2, "你想马上买入 → 只能接受卖一 7770.8", LIGHT_BLUE, BLUE, fs=10.5)
    box(ax, 5.2, 0.2, 4.3, 1.2, "你想马上卖出 → 只能接受买一 7770.6", LIGHT_BLUE, BLUE, fs=10.5)
    save(fig, "01-06-买一卖一价差.png")




# ================= 02 基差与滚 IC =================
import numpy as np

def img_basis_converge():
    rng = np.random.default_rng(7)
    days = np.arange(90, -1, -1)            # 距到期天数
    x = 90 - days                            # 第几个交易日（时间从左到右）
    idx = 7700 + np.cumsum(rng.normal(0, 9, len(days))) - 0.4 * (90 - days)
    basis = 110 * days / 90 + rng.normal(0, 4, len(days)) * (days / 90 + 0.2)
    fut = idx - basis
    fig, ax = plt.subplots(figsize=(9.5, 5))
    ax.plot(x, idx, color=DARK, lw=2.2, label="指数（现货）")
    ax.plot(x, fut, color=BLUE, lw=2.2, label="IC 期货价格")
    ax.fill_between(x, fut, idx, color=ORANGE, alpha=0.18, label="基差 = 现货 − 期货（贴水）")
    k = 20                                   # 第 20 个交易日（距到期 70 天）
    ax.annotate("", xy=(x[k], idx[k]), xytext=(x[k], fut[k]), arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=1.6))
    ax.set_ylim(idx.min() - 90, idx.max() + 170)
    ax.annotate("买入时就锁定的贴水\n（到期收敛到 0，变成你的收益）", xy=(x[k], (idx[k] + fut[k]) / 2), xytext=(42, idx.max() + 60),
                ha="center", fontsize=10.5, color=ORANGE, arrowprops=dict(arrowstyle="-", color=ORANGE))
    ax.axvline(90, color=GRAY, ls="--", lw=1)
    ax.text(88, idx.max() + 25, "到期日（第三个周五）\n两条线合一", fontsize=10.5, color=GRAY, ha="right", va="bottom")
    ax.set_xlabel("持有天数（从买入那天算起，第 90 个交易日到期）", fontsize=11)
    ax.set_ylabel("点位（示意）", fontsize=11)
    ax.set_title("同一个指数，两个价格：期货从下方收敛到现货", fontsize=13, fontweight="bold")
    ax.legend(loc="upper left", fontsize=10, frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    save(fig, "02-01-基差与收敛.png")


def img_annualize():
    labels = ["当月合约\n剩 10 天", "下月合约\n剩 20 天", "季月合约\n剩 100 天", "远季月\n剩 190 天"]
    raw = [0.35, 0.26, 1.30, 2.45]
    ann = [r * 365 / d for r, d in zip(raw, [10, 20, 100, 190])]
    x = np.arange(len(labels)); w = 0.36
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    b1 = ax.bar(x - w / 2, raw, w, color=GRAY, label="原始贴水率（屏幕上看到的）")
    b2 = ax.bar(x + w / 2, ann, w, color=BLUE, label="年化贴水率（换算后）")
    for b, v in zip(b1, raw):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.15, f"{v:.2f}%", ha="center", fontsize=10.5, color=DARK)
    for b, v in zip(b2, ann):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.15, f"{v:.1f}%", ha="center", fontsize=10.5, color=BLUE, fontweight="bold")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=10.5)
    ax.set_ylabel("%", fontsize=11)
    ax.set_title("年化 = 原始贴水 × 365 ÷ 剩余天数：剩下 10 天的 0.35% 换算出来是 12.8%，但你只能拿 10 天", fontsize=12, fontweight="bold")
    ax.legend(frameon=False, fontsize=10.5, loc="upper right")
    ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", alpha=0.25); ax.set_ylim(0, 15)
    save(fig, "02-01-年化换算.png")


def img_who_sells():
    fig, ax = plt.subplots(figsize=(10, 5.2))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    box(ax, 0.3, 6.8, 2.6, 1.6, "机构 / 量化\n持有一篮子股票\n（多头）", LIGHT_GREEN, GREEN, fs=10.5)
    box(ax, 3.6, 6.8, 2.6, 1.6, "怕指数跌\n但不想真的卖股票", LIGHT_ORANGE, ORANGE, fs=10.5)
    box(ax, 6.9, 6.8, 2.8, 1.6, "做空 IC 对冲\n（卖出开仓）", LIGHT_ORANGE, ORANGE, fs=10.5)
    arrow(ax, 2.9, 7.6, 3.6, 7.6); arrow(ax, 6.2, 7.6, 6.9, 7.6)
    box(ax, 6.9, 4.2, 2.8, 1.7, "卖的人多、买的人少\nIC 价格被压到指数下方\n= 贴水", LIGHT_RED, RED, fs=10.5)
    arrow(ax, 8.3, 6.8, 8.3, 5.9, color=RED)
    box(ax, 3.0, 4.2, 3.3, 1.7, "你：做多 IC\n接下机构的「保险单」\n赚的是他们付的保险费", LIGHT_BLUE, BLUE, fs=10.5, bold=True)
    arrow(ax, 6.9, 5.05, 6.3, 5.05, color=BLUE)
    box(ax, 0.3, 1.2, 9.4, 1.9,
        "公平价 ≈ 现货 × (1 + 资金利率 − 股息率)   →   按 2% − 1.5% 只该贴水约 0.5%/年\n"
        "实际 IC 常年贴水 3%–6%/年   →   多出来的 3%–5% 不是市场算错，是对冲需求的「溢价」",
        LIGHT_GRAY, GRAY, fs=10.5)
    arrow(ax, 8.3, 4.2, 8.3, 3.1, color=GRAY, ls="--")
    ax.text(5, 9.5, "谁在 IC 上做空？为什么要「打折」卖？", ha="center", fontsize=13, fontweight="bold")
    save(fig, "02-02-谁在做空IC.png")


def img_dividend():
    months = np.arange(1, 13)
    actual = np.full(12, 4.0)
    # 分红集中在 5–8 月，6–7 月最厚；持有期跨过分红季才会体现
    div = np.array([0.3, 0.2, 0.3, 0.6, 1.2, 2.0, 1.8, 1.0, 0.5, 0.4, 0.3, 0.3])
    raw = actual + div
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    ax.bar(months, raw, color=ORANGE, alpha=0.85, label="原始贴水（屏幕上看到的，含分红预期）")
    ax.plot(months, actual, color=BLUE, lw=2.5, marker="o", label="实际贴水（剔除分红后才是你的超额）")
    ax.axvspan(4.5, 8.5, color=GREEN, alpha=0.08)
    ax.text(6.5, raw.max() + 0.25, "分红季：原始贴水「虚高」\n多出来的那块是别人本该拿到的股息", ha="center", fontsize=10.5, color=GREEN)
    ax.set_xticks(months); ax.set_xticklabels([f"{m}月" for m in months])
    ax.set_ylabel("年化贴水率（示意，%）", fontsize=11)
    ax.set_title("分红季的厚贴水，不全是你的", fontsize=13, fontweight="bold")
    ax.legend(frameon=False, fontsize=10.5, loc="upper right"); ax.set_ylim(0, 8.5)
    ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", alpha=0.25)
    save(fig, "02-03-分红与贴水.png")


def img_return_decomp():
    scen = ["指数 +20%", "指数 0%", "指数 −20%"]
    beta = [20, 0, -20]; basis = [5, 5, 5]; div = [-1.5, -1.5, -1.5]; cost = [-0.35, -0.35, -0.35]
    x = np.arange(3)
    fig, ax = plt.subplots(figsize=(9.5, 5))
    ax.bar(x, beta, 0.5, color=GRAY, label="指数涨跌（β，你控制不了）")
    ax.bar(x, basis, 0.5, bottom=beta, color=BLUE, label="贴水收敛（α，相对 ETF 的超额）")
    ax.bar(x, div, 0.5, bottom=[b + s for b, s in zip(beta, basis)], color=ORANGE, label="少拿的股息（相对 ETF）")
    ax.bar(x, cost, 0.5, bottom=[b + s + d for b, s, d in zip(beta, basis, div)], color=RED, label="手续费 + 价差 + 机会成本")
    for i in range(3):
        tot = beta[i] + basis[i] + div[i] + cost[i]
        ax.text(i, 26.5 if tot >= 0 else tot - 2.5, f"合计 {tot:+.1f}%\n(相对名义 310 万)", ha="center", va="bottom" if tot >= 0 else "top", fontsize=10.5, fontweight="bold",
                color=GREEN if tot > 0 else RED)
    ax.axhline(0, color=DARK, lw=1)
    ax.set_xticks(x); ax.set_xticklabels(scen, fontsize=11)
    ax.set_ylabel("一年收益，相对名义价值（%）", fontsize=11)
    ax.set_title("滚 IC 一年的收益拆开看：贴水只有 +5%，指数一动就是 ±20%", fontsize=12.5, fontweight="bold")
    ax.legend(frameon=False, fontsize=10, loc="lower left"); ax.set_ylim(-28, 30)
    ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", alpha=0.25)
    save(fig, "02-04-收益拆解.png")


def img_roll_timeline():
    fig, ax = plt.subplots(figsize=(10, 3.9))
    ax.set_xlim(-16, 2.5); ax.set_ylim(0, 4.3); ax.axis("off")
    ax.plot([-15, 1.2], [2, 2], color=GRAY, lw=2)
    ax.add_patch(FancyBboxPatch((-12, 2.3), 9, 0.9, boxstyle="round,pad=0,rounding_size=0.2", fc=LIGHT_GREEN, ec=GREEN))
    ax.text(-7.5, 2.75, "移仓窗口：T−10 到 T−3", ha="center", va="center", fontsize=11, color=GREEN, fontweight="bold")
    ax.text(-7.5, 1.3, "T−7 附近：主力合约通常在这交替\n选两份合约价差最窄的一天动手", ha="center", va="top", fontsize=9.5, color=GREEN)
    ax.add_patch(FancyBboxPatch((-2.2, 2.3), 3.4, 0.9, boxstyle="round,pad=0,rounding_size=0.2", fc=LIGHT_RED, ec=RED))
    ax.text(-0.5, 2.75, "最后 2 个交易日", ha="center", va="center", fontsize=9.5, color=RED, fontweight="bold")
    ax.text(-0.5, 3.35, "流动性枯竭、价差放大\n别拖到这", ha="center", va="bottom", fontsize=9.5, color=RED)
    for t, lab in [(-14, "T−14\n开始观察"), (-3, "T−3"), (1.2, "T\n交割日")]:
        ax.plot([t], [2], "o", color=DARK, ms=7); ax.text(t, 1.85, lab, ha="center", va="top", fontsize=10)
    ax.text(-15, 3.95, "换月时间线（T = 第三个周五）", fontsize=13, fontweight="bold", va="top")
    ax.text(-15, 0.05, "做法：T−10 起每天看两份合约的成交量和买一卖一 → 选价差窄的一天 → 先平旧、立刻买新 → 记台账", fontsize=10.5, color=GRAY)
    save(fig, "02-05-换月时间线.png")


# ================= 03 解读材料 =================
def img_percentile_ruler():
    pct = [5, 10, 25, 50, 75, 90, 95, 99]
    pts = [4212, 4698, 5358, 6061, 6518, 7410, 8146, 8921]
    fig, ax = plt.subplots(figsize=(9.5, 4.8))
    ax.plot(pct, pts, color=GRAY, lw=1.5, ls="--")
    ax.scatter(pct, pts, color=DARK, zorder=3, s=36)
    for p, v in zip(pct, pts):
        ax.annotate(f"{v}", (p, v), textcoords="offset points", xytext=(0, 9), ha="center", fontsize=10)
    ax.scatter([92.7], [7771], color=RED, s=120, zorder=4)
    ax.set_ylim(3900, 9400)
    ax.annotate("现在 7771\n92.7% 分位\n（2014 年以来 92.7% 的交易日收在它下面）", (92.7, 7771), xytext=(42, 8700),
                ha="center", fontsize=10.5, color=RED, arrowprops=dict(arrowstyle="-", color=RED))
    ax.scatter([50], [6061], color=BLUE, s=90, zorder=4)
    ax.annotate("中位数 6061\n（一半时间在它下面）", (50, 6061), xytext=(28, 6800), fontsize=10.5, color=BLUE,
                arrowprops=dict(arrowstyle="-", color=BLUE))
    ax.set_xlabel("分位（2014 年以来全部交易日收盘价从低到高排列）", fontsize=11)
    ax.set_ylabel("点位", fontsize=11)
    ax.set_title("「92.7% 分位」是什么意思：把 12 年的收盘价排队，7771 站在第 92.7 百分位", fontsize=12, fontweight="bold")
    ax.spines[["top", "right"]].set_visible(False); ax.grid(alpha=0.25); ax.set_xlim(0, 100)

    save(fig, "03-03-分位标尺.png")


def img_cagr_start():
    names = ["2014 初（低点 3848）", "2015 末（7618）", "2016 末（6264）", "2018 末（4168）", "2024 低点（4451）"]
    vals = [5.7, 0.2, 2.3, 8.4, 24.0]
    cols = [BLUE, GRAY, GRAY, ORANGE, RED]
    fig, ax = plt.subplots(figsize=(9.5, 4.6))
    b = ax.barh(names[::-1], vals[::-1], color=cols[::-1], height=0.55)
    for bb, v in zip(b, vals[::-1]):
        ax.text(v + 0.3, bb.get_y() + bb.get_height() / 2, f"年化 {v}%", va="center", fontsize=11)
    ax.set_xlabel("到 2026-09 的年化复合增速（CAGR）", fontsize=11)
    ax.set_title("同一条路，从不同年份起算，年化从 0.2% 到 24%", fontsize=13, fontweight="bold")
    ax.set_xlim(0, 28); ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="x", alpha=0.25)
    save(fig, "03-03-起算点.png")


def img_fit_r2():
    rng = np.random.default_rng(3)
    t = np.linspace(0, 12.6, 300)
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.4))
    for ax, noise, r2, title in [(axes[0], 0.32, 0.08, "中证 500（示意）：涨跌靠脉冲，趋势线解释不了"), (axes[1], 0.03, 0.95, "一条「有趋势」的曲线（示意）：R² 会接近 1")]:
        y = 3848 * np.exp((0.057 * t) + np.cumsum(rng.normal(0, noise, len(t))))
        k, b = np.polyfit(t, np.log(y), 1)
        ax.plot(t, y, color=GRAY, lw=1.4)
        ax.plot(t, np.exp(k * t + b), color=RED, lw=2)
        ax.set_title(f"{title}\nR² ≈ {r2}", fontsize=11)
        ax.set_xlabel("年（2014 起）"); ax.set_yscale("log"); ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("点位（对数坐标）")
    fig.suptitle("R² 衡量「趋势线能解释多少」：0.08 意味着 92% 的波动和时间无关", fontsize=12.5, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    save(fig, "03-03-拟合R2.png")


def img_overfit():
    th = np.linspace(2, 10, 60)
    spike = 12 * np.exp(-((th - 6) ** 2) / 0.08) + 1
    plateau = 8 / (1 + np.exp(-(th - 5) * 1.5)) + 0.5
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.5, 4.4))
    a1.plot(th, spike, color=RED, lw=2, label="孤立高峰：阈值一动就崩")
    a1.plot(th, plateau, color=BLUE, lw=2, label="平缓高地：邻近参数也差不多")
    a1.axvline(6, color=RED, ls=":", lw=1)
    a1.set_xlabel("贴水阈值参数（%）"); a1.set_ylabel("回测年化（示意）"); a1.legend(frameon=False, fontsize=10)
    a1.set_title("参数扫描：看邻域，不看最高点", fontsize=11.5); a1.spines[["top", "right"]].set_visible(False)
    x = np.arange(3); w = 0.36
    a2.bar(x - w / 2, [18, 11, 6], w, color=RED, label="样本内（调参数用的）")
    a2.bar(x + w / 2, [3, 6, 5.5], w, color=BLUE, label="样本外（留出来验证的）")
    a2.set_xticks(x); a2.set_xticklabels(["挑出来的「最优」", "一般策略", "简单基线"], fontsize=10.5)
    a2.set_ylabel("年化（示意）"); a2.legend(frameon=False, fontsize=10)
    a2.set_title("样本内 18% → 样本外 3%：这就是过拟合", fontsize=11.5); a2.spines[["top", "right"]].set_visible(False)
    fig.suptitle("回测里两种最常见的自欺", fontsize=12.5, fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    save(fig, "03-05-过拟合.png")


# ================= 04 实战 =================
def img_steps():
    fig, ax = plt.subplots(figsize=(10.5, 4.2))
    ax.set_xlim(0, 10.5); ax.set_ylim(0, 4.2); ax.axis("off")
    steps = [("① 问券商", "带着 9 个问题\n要到真实的数字", LIGHT_GRAY, GRAY),
             ("② 算账", "04/02 的 Excel\n算清占用、扛跌、止损", LIGHT_BLUE, BLUE),
             ("③ 仿真盘", "练 1–2 周\n把流程走一遍", LIGHT_GRAY, GRAY),
             ("④ 1 手实盘 1 个月", "目标不是赚钱\n是验证每个环节", LIGHT_ORANGE, ORANGE),
             ("⑤ 复盘 → 加到 2 手", "补勾 21–25 条\n再过四道闸门", LIGHT_GREEN, GREEN)]
    x = 0.2
    for i, (t, d, fc, ec) in enumerate(steps):
        box(ax, x, 1.3, 1.85, 1.9, f"{t}\n\n{d}", fc, ec, fs=10)
        if i < 4:
            arrow(ax, x + 1.85, 2.25, x + 2.05, 2.25, color=DARK)
        x += 2.05
    ax.text(5.25, 3.75, "实战的五步台阶 + 一道闸门：每一步没过，不进下一步", ha="center", fontsize=13, fontweight="bold")
    ax.text(5.25, 0.5, "开仓前先过 04/04 第 1–20 条；闸门在 ⑤：22 行日志能解释每一笔盈亏 → 才有资格谈加仓", ha="center", fontsize=10.5, color=GRAY)
    save(fig, "04-00-四步台阶.png")
# -*- coding: utf-8 -*-


# ---------- 03-04 规则三件套 + 每日动作优先级 ----------
def img_rule_and_priority():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 5.2), gridspec_kw={"width_ratios": [1.15, 1]})
    for ax in (a1, a2):
        ax.set_xlim(0, 10); ax.set_ylim(-0.9, 10); ax.axis("off")
    # 左：规则三件套
    a1.text(5, 9.3, "一条规则 = 指标 + 关系 + 阈值", ha="center", fontsize=13, fontweight="bold")
    box(a1, 0.3, 6.2, 3.0, 1.9, "指标\n年化实际贴水率", LIGHT_BLUE, BLUE, fs=11, bold=True)
    box(a1, 3.7, 6.2, 1.6, 1.9, "关系\n>", LIGHT_GRAY, GRAY, fs=12, bold=True)
    box(a1, 5.7, 6.2, 1.6, 1.9, "阈值\n6%", LIGHT_ORANGE, ORANGE, fs=12, bold=True)
    a1.text(8.1, 7.15, "→ 一句可读、\n   可校验的判断", fontsize=10, color=GRAY, va="center")
    rows = [("规则组", "多条规则按「全部满足 ALL」或「任一满足 ANY」组合\n可嵌套：(低位 且 厚贴水) 或 极低分位"),
            ("策略", "买入规则组 + 卖出规则组 + 移仓规则\n风控规则 + 资金设置"),
            ("为什么拆", "一期把阈值藏在代码注释里\n「原始贴水 6%」和「实际贴水 6%」混用，没人发现\n→ 口径写进配置，保存时校验，报告里复述")]
    y = 5.3
    for k, v in rows:
        box(a1, 0.3, y - 1.35, 2.1, 1.35, k, LIGHT_GRAY, GRAY, fs=9.5, bold=True)
        box(a1, 2.4, y - 1.35, 7.3, 1.35, v, "white", GRAY, fs=9)
        y -= 1.55
    # 右：每日动作优先级
    a2.text(5, 9.3, "每个交易日：引擎按顺序问，只做一个动作", ha="center", fontsize=13, fontweight="bold")
    steps = [("1 风控", "止损线破了吗？高于基准线 20%？", LIGHT_RED, RED),
             ("2 移仓", "距最后交易日 ≤ N 天？", LIGHT_ORANGE, ORANGE),
             ("3 卖出", "卖出规则组满足了吗？", LIGHT_GREEN, GREEN),
             ("4 买入", "空仓？买入规则组满足了吗？", LIGHT_BLUE, BLUE),
             ("结算", "按当日结算价盯市：权益、占用、可用", LIGHT_GRAY, GRAY)]
    y = 8.2
    for i, (k, v, fc, ec) in enumerate(steps):
        box(a2, 0.3, y - 1.25, 1.9, 1.25, k, fc, ec, fs=11, bold=True)
        box(a2, 2.2, y - 1.25, 4.8, 1.25, v, "white", ec, fs=9.3)
        if i < len(steps) - 1:
            a2.text(5.0, y - 1.45, "↓ 否", ha="center", fontsize=8.5, color=GRAY)
            a2.text(9.95, y - 0.62, "是 → 执行，\n   今天结束", fontsize=8, color=ec, va="center", ha="right")
        y -= 1.65
    a2.text(5, -0.6, "风控优先于移仓：回撤已击穿止损线时，不应继续移仓扛单", ha="center", fontsize=9.5, color=GRAY)
    save(fig, "03-04-规则与优先级.png")



# ---------- 04-01 开户问询卡 ----------
def img_broker_questions():
    fig, ax = plt.subplots(figsize=(11, 6.9))
    ax.set_xlim(0, 11); ax.set_ylim(0, 7.0); ax.axis("off")
    cols = [
        ("三组数字", LIGHT_BLUE, BLUE,
         ["① 保证金：交易所 x% + 公司加 y% = ?%\n   长假前会提到多少？",
          "② 三条线：预警 / 追保 / 强平\n   各在风险度多少？盘中触发给多久？",
          "③ 费率：开仓 / 平昨 / 平今\n   按成交额万分之几？有没有资金门槛？"]),
        ("四个功能", LIGHT_GREEN, GREEN,
         ["④ 条件单是服务器托管吗？\n   关掉 App 还有效吗？",
          "⑤ 有没有移仓 / 一键换月？\n   是两张限价单还是市价单？",
          "⑥ 可用资金能买货基 / 逆回购吗？\n   当天卖出能不能立刻用来补保证金？",
          "⑦ 结算单在 App 哪里看？几点出？"]),
        ("两张门票", LIGHT_ORANGE, ORANGE,
         ["⑧ 股指期货交易权限：\n   50 万验资 5 日 + 知识测试 + 交易经历\n   （以公司和交易所现行规定为准）",
          "⑨ 仿真账户：能给吗？\n   数据和手续费规则和实盘一样吗？"]),
    ]
    x = 0.2
    for title, fc, ec, items in cols:
        w = 3.45
        box(ax, x, 0.95, w, 5.3, "", "white", ec, r=0.35)
        box(ax, x, 5.5, w, 0.75, title, fc, ec, fs=13, bold=True)
        y = 5.1
        for it in items:
            lines = it.count("\n") + 1
            h = 0.3 + 0.24 * lines
            ax.text(x + 0.18, y, it, fontsize=9.3, va="top", color=DARK, linespacing=1.45)
            y -= h + 0.22
        x += 3.6
    ax.text(5.5, 6.7, "开户前问询卡：要到的是数字，不是「放心」", ha="center", fontsize=13.5, fontweight="bold")
    box(ax, 0.2, 0.15, 10.4, 0.6, "红旗：只说「保证金最低」「手续费全网最低」却说不出追保时限；催你今天就入金；不给书面费率表", LIGHT_RED, RED, fs=10)
    save(fig, "04-01-开户问询卡.png")


# ---------- 04-03 1 手试运行时间线 ----------
def img_trial_timeline():
    fig, ax = plt.subplots(figsize=(11.5, 4.8))
    ax.set_xlim(0, 11.5); ax.set_ylim(0, 4.8); ax.axis("off")
    ax.plot([0.3, 11.2], [2.4, 2.4], color=GRAY, lw=2.2)
    marks = [
        (1.3, "D−14 ~ D−7", "开户、验资、银期转账\n仿真盘练 1–2 周", LIGHT_GRAY, GRAY, 1),
        (3.65, "D−1", "记基准：指数 / 合约 / 基差\n写好止损点位", LIGHT_BLUE, BLUE, -1),
        (5.75, "D0", "限价开 1 手\n立刻挂止损单", LIGHT_ORANGE, ORANGE, 1),
        (8.0, "每个交易日", "收盘后记一行日志\n每周五复盘 3 问", LIGHT_GREEN, GREEN, -1),
        (10.3, "D+21 月末", "月末 5 问 + 通过标准\n决定：加仓 / 再跑 / 停", LIGHT_RED, RED, 1),
    ]
    for x, t, d, fc, ec, side in marks:
        ax.plot([x], [2.4], "o", color=ec, ms=11, zorder=5)
        if side == 1:
            box(ax, x - 1.1, 2.8, 2.2, 1.0, d, fc, ec, fs=8.8)
            ax.text(x, 3.95, t, ha="center", va="bottom", fontsize=10.5, fontweight="bold", color=ec)
        else:
            box(ax, x - 1.1, 1.0, 2.2, 1.0, d, fc, ec, fs=8.8)
            ax.text(x, 0.85, t, ha="center", va="top", fontsize=10.5, fontweight="bold", color=ec)
    ax.text(5.75, 4.65, "1 手试运行 1 个月：目标不是赚钱，是把每个环节走一遍", ha="center", va="top", fontsize=13, fontweight="bold")
    ax.text(5.75, 0.12, "中途被止损 / 被追保 / 遇到换月，都算「验证到了」——写进日志，不算失败", ha="center", va="bottom", fontsize=10, color=GRAY)
    save(fig, "04-03-试运行时间线.png")


# ---------- 04-04 加仓闸门 ----------
def img_add_position_gate():
    fig, ax = plt.subplots(figsize=(10.5, 7.2))
    ax.set_xlim(0, 10.5); ax.set_ylim(0, 7.6); ax.axis("off")
    ax.text(5.25, 7.3, "从 1 手到 2 手：四道闸门，顺序不能反", ha="center", fontsize=13.5, fontweight="bold")
    gates = [("闸门 1", "月末 5 问全部答得上来？\n每一笔盈亏都能解释来源？"),
             ("闸门 2", "加到 2 手后占用率 ≤ 50%？\n（按公司实际保证金率算）"),
             ("闸门 3", "止损单挂好了？止损点位写下来了？\n家里人也知道怎么办？"),
             ("闸门 4", "试运行期 22 个交易日日志一行不缺？\n中间没有「忘了记」的日子？")]
    y = 6.8
    for i, (k, q) in enumerate(gates):
        box(ax, 0.3, y - 1.0, 1.4, 1.0, k, LIGHT_GRAY, GRAY, fs=11, bold=True)
        box(ax, 1.8, y - 1.0, 5.6, 1.0, q, "white", BLUE, fs=10)
        ax.text(7.7, y - 0.5, "否 →", fontsize=10.5, color=RED, va="center", fontweight="bold")
        ax.text(8.2, y - 0.5, "不加仓。回到 1 手，\n把没过的那一项补上", fontsize=9, color=RED, va="center")
        if i < 3:
            arrow(ax, 4.6, y - 1.0, 4.6, y - 1.2, color=GREEN)
            ax.text(4.75, y - 1.1, "是", fontsize=9.5, color=GREEN, va="center")
        y -= 1.2
    arrow(ax, 4.6, y - 0.0, 4.6, y - 0.3, color=GREEN)
    box(ax, 1.8, y - 1.25, 5.6, 0.95, "四道全过 → 加到 2 手\n然后：每日日志照记，占用率每周看，换月前重算", LIGHT_GREEN, GREEN, fs=10.5, bold=True)
    ax.text(5.25, 0.15, "加仓不是奖励，是责任变重：名义从 155 万变 311 万，每跌 1% 从亏 1.55 万变 3.1 万", ha="center", fontsize=9.5, color=GRAY)
    save(fig, "04-04-加仓闸门.png")


# ---------- 03-07 策略全景：精讲 1 个、比较 1 个、不做 4 个 ----------
def img_strategy_map():
    fig, ax = plt.subplots(figsize=(12, 6.5))
    ax.set_xlim(0, 12); ax.set_ylim(0, 6.5); ax.axis("off")
    ax.text(6, 6.2, "中证 500 策略全景：材料精讲 1 个 · 只做比较 1 个 · 明确不做 4 个", ha="center", fontsize=13.5, fontweight="bold")
    box(ax, 4.5, 5.25, 3, 0.6, "想持有 / 交易中证 500", LIGHT_GRAY, DARK, fs=11.5, bold=True)
    # 三块面板
    box(ax, 0.2, 1.35, 5.6, 3.4, "", LIGHT_BLUE, BLUE)
    box(ax, 6.1, 1.35, 2.9, 3.4, "", LIGHT_GREEN, GREEN)
    box(ax, 9.3, 1.35, 2.5, 3.4, "", LIGHT_GRAY, GRAY)
    arrow(ax, 5.6, 5.25, 3.2, 4.8, color=DARK)
    arrow(ax, 6.0, 5.25, 7.55, 4.8, color=DARK)
    arrow(ax, 7.2, 5.25, 10.3, 4.8, color=GRAY)
    # 左：滚 IC
    ax.text(3.0, 4.45, "滚 IC（期货多头）  ★ 材料唯一精讲 · 本课 01/02/04", ha="center", fontsize=11, fontweight="bold", color=BLUE)
    labels = ["①买", "②卖", "③换月", "④风控", "⑤资金"]
    for k, t in enumerate(labels):
        box(ax, 0.35 + k * 1.1, 3.65, 1.0, 0.5, t, "white", BLUE, fs=9.5)
    ax.text(3.0, 3.25, "变体 = 只改第 ① 行「什么时候买」，其余四格几乎不动", ha="center", fontsize=10, fontweight="bold")
    chips = ["贴水阈值", "趋势线", "分位", "日历", "不追高"]
    for k, t in enumerate(chips):
        box(ax, 0.35 + k * 1.1, 2.45, 1.0, 0.5, t, LIGHT_ORANGE, ORANGE, fs=9.5)
    ax.text(3.0, 1.8, "PRD 的「15 个策略」= 这些条件的组合\n定义不在材料里 → 向同事要策略清单 + 回测报告", ha="center", fontsize=9.5, color=DARK, linespacing=1.5)
    # 中：ETF
    ax.text(7.55, 4.45, "买 500ETF / 增强", ha="center", fontsize=11, fontweight="bold", color=GREEN)
    ax.text(7.55, 3.55, "现货 · 无杠杆\n几百元起 · 不会被强平\n拿股息、付管理费", ha="center", va="center", fontsize=9.5, linespacing=1.6)
    ax.text(7.55, 1.85, "材料只做比较（02/04）\nETF 自身怎么买：本课不教", ha="center", fontsize=9.5, color=DARK, linespacing=1.5)
    # 右：不做
    ax.text(10.55, 4.45, "PRD 明确「本期不做」", ha="center", fontsize=11, fontweight="bold", color=GRAY)
    for k, t in enumerate(["跨期套利（两张合约价差）", "多空 / 对冲（两条腿）", "定投（现货）", "网格（现货）"]):
        box(ax, 9.45, 3.75 - k * 0.6, 2.2, 0.48, t, "white", GRAY, fs=9)
    ax.text(6.0, 0.75, "门槛差在「知识」和「操作」，不在资金：1 手占用 23.3 万；按占用 ≤ 50% + 留 10 万备用金，账户 50–100 万起步", ha="center", fontsize=10, color=GRAY)
    save(fig, "03-07-策略全景.png")


if __name__ == "__main__":
    # 全量重跑：按定义顺序调用所有 img_* 函数（新增函数不用再改这里）。
    # 只重跑一张：python -c "import gen_images as g; g.img_steps()"
    for name, fn in list(globals().items()):
        if name.startswith("img_") and callable(fn):
            fn()
