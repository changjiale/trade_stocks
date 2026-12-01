# images/ —— 配图是怎么来的

> 给后来的人（包括换了 agent、新开对话的 AI）看的说明。读完这一页，你应该能：知道图是用什么画的、怎么重跑一张 / 全部、怎么改一张图、新建一张图时怎么命名。

## 一句话

**这里全部 32 张图都是用代码画的，不是 AI 生图，也不是截图。** 画图脚本就放在本目录：[`gen_images.py`](gen_images.py)（约 760 行）。改文字、改数字、改配色 → 改脚本 → 重跑 → 新图覆盖旧图。md 里引用的是相对路径，文件名不变就不用动 md。

## 用什么做的

| 项目 | 说明 |
|---|---|
| 工具 | **matplotlib**（`Agg` 后端，无窗口，纯输出文件） |
| 画法 | `FancyBboxPatch`（圆角方框）+ `FancyArrowPatch`（箭头）+ `ax.text`（文字）手工拼出来的示意图；曲线类（盈亏图、扛跌距离、基差收敛）用 `ax.plot` 画 |
| 字体 | macOS 系统自带 **PingFang**：`FONT = "/System/Library/Fonts/PingFang.ttc"`，通过 `fm.fontManager.addfont` 注册；`axes.unicode_minus = False` 让负号正常显示 |
| 输出 | PNG，`dpi=160`，`bbox_inches="tight"`，白底，输出到**脚本所在目录** |
| 风格 | 矢量风扁平示意图：浅色填充 + 同色系描边，标题一行加粗，底部一行灰色注释 |

调色板（脚本顶部常量，所有图统一用）：

| 常量 | 色值 | 用途 |
|---|---|---|
| `BLUE` | `#2f6fd6` | 主概念 / 当前步骤 |
| `ORANGE` | `#e67e22` | 警示 / 需要注意的环节 |
| `RED` | `#d63031` | 亏损 / 危险 / 错误 |
| `GREEN` | `#27ae60` | 盈利 / 通过 / 正确 |
| `GRAY` | `#8a94a6` | 次要信息 / 箭头 / 注释 |
| `DARK` | `#2d3436` | 标题 / 正文 |
| `LIGHT_*` | 对应浅色 | 方框填充 |

## 怎么运行

```bash
# 环境：需要 python3 + matplotlib（本机可用 /tmp/mdvenv/bin/python，matplotlib 3.9.4）
cd futures_demo/learn/images

# 全量重跑：按脚本里的定义顺序调用所有 img_* 函数，32 张全部重生成
python gen_images.py

# 只重跑一张（推荐，10 秒内）：import 进来直接调那个函数
python -c "import gen_images as g; g.img_steps()"
```

`__main__` 里是**自动扫描**所有 `img_` 开头的函数，新增一个函数不用再改入口。

## 命名约定

- 图片文件名：`<模块>-<篇号>-<图名>.png`，和引用它的 md 同目录编号。例如 `02-03-分红与贴水.png` 被 `02-基差与滚IC/03-贴水里的分红-原始贴水vs实际贴水.md` 引用。跨篇通用的图用 `00-`（如 `00-指数与两种跟踪方式.png`）或 `04-00-`（如 `04-00-四步台阶.png`，被学习地图、README、03/01、04/01、04/04 共 5 处引用）。
- 脚本里的函数：`img_<英文名>()`，函数体上方有一行 `# ---------- 02-03 分红与贴水 ----------` 注释；函数最后一行 `save(fig, "02-03-分红与贴水.png")`。
- md 里引用：模块目录下的 md 用 `../images/xxx.png`，learn 根目录的 md 用 `images/xxx.png`。

## 改一张图的标准流程

1. 在 `gen_images.py` 里按文件名搜 `save(fig, "要改的文件名.png")`，往上找到对应的 `img_xxx()` 函数。
2. 改文字 / 数字 / 坐标。坐标用的是 `ax.set_xlim / set_ylim` 定义的虚拟画布，`box(ax, x, y, w, h, text, fc, ec, fs)` 里的 x、y 就是这个画布上的位置。
3. 单张重跑：`python -c "import gen_images as g; g.img_xxx()"`，会打印 `wrote .../xxx.png`。
4. **打开图看一眼**：中文有没有变成方框（字体问题）、文字有没有溢出方框、箭头有没有错位。matplotlib 不会自动换行，文字里的换行靠 `\n`，方框变窄就要手动断行。
5. 回到引用它的 md，看图下面那段 alt 文字 / 说明是否还和图一致；不一致就一起改。
6. 不要直接用图片编辑器改 PNG——下次重跑就会被覆盖。所有修改都必须落在脚本里。

## 新建一张图

1. 在 `gen_images.py` 末尾加 `def img_xxx():`，照着现有的函数复制一个改（画布、标题、方框、箭头、`save`）。
2. 文件名按上面的约定起；`save()` 的第二个参数就是文件名。
3. 在要引用的 md 里加 `![说明](../images/xx-xx-xxx.png)`，alt 文字要写清楚图里讲了什么（换 agent / 纯文本阅读时靠它理解）。
4. 更新下方的对照表和仓库根 [`README.md`](../../../README.md)、[`learn/README.md`](../README.md) 里的「32 张」数字。

## 非 macOS 环境

`FONT` 指向 PingFang，Linux / Windows 没有。改成分系统自带的中文字体即可，例如：

- Linux：`/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc`（`apt install fonts-noto-cjk`）
- Windows：`C:/Windows/Fonts/msyh.ttc`（微软雅黑）

只改 `FONT` 这一行，其它不用动。字体不对的表现是图里中文全是「□」。

## 图 ↔ 函数 ↔ 引用 对照表

| 图片 | 生成函数 | 被哪些 md 引用 |
|---|---|---|
| `00-指数与两种跟踪方式.png` | `img_index_and_tracking()` | 01/00 预备 |
| `01-01-股票vs期货.png` | `img_stock_vs_futures()` | 01/01 |
| `01-01-多头空头盈亏图.png` | `img_payoff()` | 01/01 |
| `01-01-开仓平仓时间线.png` | `img_open_close_timeline()` | 01/01 |
| `01-02-四个月份的合约.png` | `img_contracts()` | 01/02 |
| `01-02-一手名义价值.png` | `img_notional()` | 01/02 |
| `01-02-行情卡片.png` | `img_quote_card()` | 01/02 |
| `01-03-保证金是押金.png` | `img_margin()` | 01/03 |
| `01-03-两层保证金.png` | `img_two_layer_margin()` | 01/03 |
| `01-04-逐日盯市流程.png` | `img_flow()` | 01/04 |
| `01-04-账户三个数.png` | `img_three_numbers()` | 01/04 |
| `01-05-占用率与扛跌距离.png` | `img_liquidation_curve()` | 01/05 |
| `01-05-可用资金随跌幅.png` | `img_available_vs_drop()` | 01/05 |
| `01-05-跌停盘口.png` | `img_limit_down()` | 01/05 |
| `01-06-手续费对比.png` | `img_fees()` | 01/06 |
| `01-06-买一卖一价差.png` | `img_bid_ask()` | 01/06 |
| `02-01-基差与收敛.png` | `img_basis_converge()` | 02/01 |
| `02-01-年化换算.png` | `img_annualize()` | 02/01 |
| `02-02-谁在做空IC.png` | `img_who_sells()` | 02/02 |
| `02-03-分红与贴水.png` | `img_dividend()` | 02/03 |
| `02-04-收益拆解.png` | `img_return_decomp()` | 02/04 |
| `02-05-换月时间线.png` | `img_roll_timeline()` | 02/05 |
| `03-03-分位标尺.png` | `img_percentile_ruler()` | 03/03 |
| `03-03-起算点.png` | `img_cagr_start()` | 03/03 |
| `03-03-拟合R2.png` | `img_fit_r2()` | 03/03 |
| `03-04-规则与优先级.png` | `img_rule_and_priority()` | 03/04 |
| `03-05-过拟合.png` | `img_overfit()` | 03/05 |
| `03-07-策略全景.png` | `img_strategy_map()` | 03/07 |
| `04-00-四步台阶.png` | `img_steps()` | 学习地图、课程 README、03/01、04/01、04/04 |
| `04-01-开户问询卡.png` | `img_broker_questions()` | 04/01 |
| `04-03-试运行时间线.png` | `img_trial_timeline()` | 04/03 |
| `04-04-加仓闸门.png` | `img_add_position_gate()` | 04/04 |

> 注意：PingFang（HK 版 .ttc）缺个别简体字形（如「远」），保存时会出现 `Glyph ... missing from font` 警告并在图里显示为方框。遇到就换一个字（例如「远月」写成「两张合约」），或换 Noto Sans CJK。

## 一条底线

图里的数字是**示意**，用来讲机制，不是实时行情，也不是任何一家的真实费率。正文里讲真实数字的地方以文字为准；如果图和文字对不上，先怀疑图，再查文字。
