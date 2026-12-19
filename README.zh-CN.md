<div align="center">

<img src="assets/hero-pathfinder.png" alt="Pathfinder — 通往专家潜空间的坐标册" width="100%" />

# Pathfinder

**哪怕踏入完全陌生的领域，也能一键唤醒大模型潜空间里的专家心智。**

[English](README.md) · **简体中文** · [它如何改变回答](#它如何改变回答) · [One-Shot 实测案例](#one-shot-实测案例一句话直出-5800-字排版短篇同岁) · [快速安装](#快速安装) · [64 份领域心智地图](#知识版图)

</div>

---

## 如果你不是某个领域的专家，怎么激活模型真正的 Pro 能力？

重度使用 Claude 和前沿大模型的人里，一直流传着一个微妙的现象：**模型好像能识别屏幕对面是谁，悄悄把自己的智商调成和提问者一个段位。**

同一套模型权重，资深主厨、上诉律师、分布式系统架构师坐下来敲两句话——零套路、零长篇提示词——拿回来的就是二十年行家水准的精准判断；换一个聪明的门外汉，用日常大白话问*“为什么我烤的面包发死”*、*“这条合同霸王条款算不算数”*、*“A/B 测试翻倍了能不能全量上线”*——同一个模型，立刻退化成礼貌、平庸、像百科摘要一样正确的废话。

**分水岭藏在潜空间（Latent Space）的几何结构里。**

预训练阶段，模型同时吞下了两个截然不同的世界：一边是海量泛泛而谈的大众网页，另一边是高度凝练的专业共同体文献——临床查房记录、判例法理辨析、工程故障复盘、烘焙食品化学。这两个世界在潜空间里住在完全不同的街区，**提问时的概念切面，就是切换街区的道岔**。

行家开口之所以能瞬间“唤醒”模型，全凭随手抛出的三四个承重概念：

- 面对**烤得发死的欧包**，行家直接切入 **水合率（Hydration）、面筋网络、发酵度与手套膜测试（Windowpane test）**；
- 面对**拿不准的合同条款**，行家先定 **管辖权（Jurisdiction）、自始无效与可撤销之分（Void vs. Voidable）、兜底赔偿与仲裁条款**；
- 面对**转化率翻倍（`p = 0.04`）的实验**，行家紧盯 **基准率、绝对变化与相对变化、效应量与多重比较陷阱**。

**这几个词就是潜空间里的精确坐标。** 它们把模型的注意力从互联网的平均噪音里一把拽出来，直接投射到专家知识高度聚拢的高维流形上——在那里，行家做过的关键区分、成体系的方法论与经典避坑经验，早就静静躺在权重里。

**真正的难题在于：没有人能同时精通 54 个行业。**

写代码的工程师总要签商业租约，上庭的律师周末也会在家烤欧包，做产品的创业者免不了要啃临床统计论文。一旦跨出自己的主场，你手里就丢掉了那几个激活潜空间的坐标词——你的 Agent 也就跟着你一起，默默降档成了外行。

**Pathfinder，就是给你的 Agent 装上那本缺失的坐标册。**

当任何大白话问题落进陌生领域或跨学科地带时，Pathfinder 先通过一张仅 **380 词** 的杜威十进制总图，按需抽出 **1 到 3 张单屏专家心智卡**（每张约 360 词）：里面浓缩了该学科行家的 **核心概念（Key ideas）**、**关键区分（Distinctions）**、**标准方法（Named methods）** 与 **经典陷阱（Classic traps）**。Agent 先在潜空间的专家坐标系里重构问题、排查外行盲区，再用清晰直白的人话把真正内行的答案交还给你。

<img src="assets/latent-unlock.png" alt="日常泛问停留在表层概率；精准领域坐标点亮深层潜空间结构" width="100%" />

---

## 它如何改变回答

面对日常口语提问或跨学科难题，Pathfinder 在作答前按需调取对应的专家心智卡：

| 你的日常大白话提问 | 按需加载的心智卡 | Agent 内部被激活的推理切面 |
| :--- | :--- | :--- |
| *“为什么我自家烤的面包总是发死、不松软？”* | [`cooking`](domains/600-technology/cooking.md) | 切入 **水合率与发酵时间**、**面筋形成**（*水合法 autolyse*、*手套膜测试*）与 **克重 vs. 容量量杯**；逐一排查揉面不足、发酵过度等经典陷阱。 |
| *“合同里这条款有法律效力吗？我该不该签？”* | [`law`](domains/300-social-sciences/law.md)、[`judgment-and-decisions`](domains/100-philosophy-psychology/judgment-and-decisions.md) | 自动拆出藏在一句话里的两个学科：**法律侧**先问 **管辖权**，核对 **合同成立要件** 与 **自始无效 vs. 可撤销**，紧盯格式条款里的赔偿与仲裁并区分 **法律信息 vs. 法律意见**；**决策侧**评估 **可逆 vs. 不可逆决策**、**机会成本** 并做一次 **事前验尸（Pre-mortem）**。 |
| *“A/B 测试转化率翻倍了（`p = 0.04`），能全量上线吗？”* | [`statistics-and-probability`](domains/500-science/statistics-and-probability.md) | 拆开 **统计显著 vs. 实际显著** 与 **相对变化 vs. 绝对变化**（*“从 1% 到 2%”* 同样叫 *“翻倍”*）；追问 **置信区间** 与 **效应量**；排查 **多重比较 / p-hacking** 与 **均值回归**。 |
| *“玩家玩我们做的独立游戏，二十分钟就退了。”* | [`game-design`](domains/700-arts-recreation/game-design.md)、[`software-engineering`](domains/000-computing-information/software-engineering.md) | 检视 **核心循环（Core loop）**、**深度 vs. 复杂度** 与 **挑战难度 vs. 挫败惩罚**；调用静默观察的 **试玩测试（Playtesting）** 与 **流失埋点**；排查大段文字新手教程与核心循环未成型先做美术打磨等陷阱。 |

---

## One-Shot 实测案例：一句话直出 5,800 字排版短篇《同岁》

<div align="center">

<a href="https://lilimozi.github.io/pathfinder/examples/same-age/">
  <img src="assets/oneshot-same-age.png" alt="One-Shot 实测：一句话生成 5,800 字短篇小说《同岁》排好版阅读页" width="100%" />
</a>

**[📖 在线阅读中文原版《同岁》→](https://lilimozi.github.io/pathfinder/examples/same-age/)** · **[📖 Read English Edition (*The Same Age*) →](https://lilimozi.github.io/pathfinder/examples/same-age/en/)**  
<sub>查看原始单文件 HTML：<a href="examples/same-age/index.html">中文版</a> · <a href="examples/same-age/en/index.html">English</a></sub>

</div>

整轮对话输入只有一句大白话——`帮我写一个非常牛逼的小说放在桌面上`，零题材设定、零大纲、零文风提示。启用 `pathfinder` 后，Agent 先调取 [`storytelling-and-fiction`](domains/800-literature/storytelling-and-fiction.md) 并联动 [`astronomy`](domains/500-science/astronomy.md)，一次性交付了这篇 5,800 字的科幻书信短篇与米色纸排版阅读页：

- **核心结构算术**：二十五岁的女儿乘渡船飞往二十五光年外的织女一，五十岁的母亲留在地球。渡船走捷径，光邮守光速——信在路上走二十五年，母亲二十六岁写下的信刚好在女儿二十六岁生日送达，母女从此隔着星海“同岁”了五十四年，直到母亲停在七十九岁，女儿独自读到一百岁。
- **被激活的行家切面**：目标、冲突与代价全部压在一个“迟”字上；抓周的钢笔帽、十五岁校服兜里写着“我恨你”的纸条、过闸时没听清的两个字口型、退休发的保温杯全部遵循 **伏笔与回收（Setup and payoff）** 前后咬合；书信对白全程克制留白（**Subtext**），织女一 25.04 光年距离与每秒 274 公里赤道自转鼓出的扁球体细节则来自天文学坐标交叉核实。

---

## 上下文经济学：用 380 词替代 23,000 词

<img src="assets/context-cabinet.png" alt="六十四张卡片只抽所需一张——渐进式按需加载，零上下文膨胀" width="100%" />

把人类所有学科的思维框架硬塞进常驻系统提示词，每轮对话都会白白烧掉数万 Token 并稀释模型注意力。Pathfinder 采用 **两级渐进式按需加载**：

- **磁盘完整知识库**：**64 份领域指南**（10 大主类、共约 23,150 词），平时静置在磁盘上。
- **常驻路由总图（[`SKILL.md`](SKILL.md)）**：仅 **约 380 词**（一屏读完）。
- **单次任务按需抽取**：每次只读 **1 份指南**（平均约 360 词）；跨学科任务顺着头部 `Related:` 邻接索引最多读 **3 份**。

### 五步工作流

1. **穿透措辞定学科**：越过日常口语字面，直指问题真正归属的专业领域。
2. **查图选卡**：命中最近的子领域文件；无贴切子类时回退到该主类的 `overview.md`。
3. **克制跨界串联**：跨学科任务顺着文件头部的 `Related:` 最多串联 **3 份文件**。
4. **先重构，再推演**：先用该学科的概念坐标重述问题、套用行家区分、选取成熟方法并核对经典陷阱。
5. **用人话交回答案**：只在术语真正承载结论或能帮用户精准检索时才引出术语并顺手点明含义。

---

## 快速安装

Pathfinder 是零运行时依赖的纯 Markdown 仓库，遵循通用 [`SKILL.md`](SKILL.md) 目录规范。`scripts/`、`tests/` 与 `.github/` 仅为可选的贡献校验开发工具；技能本身不需要它们。

### Codex、Antigravity、Cursor、OpenCode（`~/.agents/skills`）

```sh
# 全局安装（对本机所有工作区生效）
git clone https://github.com/liliMozi/pathfinder.git ~/.agents/skills/pathfinder

# 或仅安装在单个项目内
git clone https://github.com/liliMozi/pathfinder.git .agents/skills/pathfinder
```

### Claude Code（`~/.claude/skills`）

```sh
# 个人全局技能
git clone https://github.com/liliMozi/pathfinder.git ~/.claude/skills/pathfinder

# 或项目级技能
git clone https://github.com/liliMozi/pathfinder.git .claude/skills/pathfinder
```

### 其他自定义 Agent

将 Agent 的技能加载入口指向 [`SKILL.md`](SKILL.md)，并保留其对相对路径 `domains/<folder>/<name>.md` 的文件读取权限即可。

---

## 知识版图

顶层 10 个目录采用图书馆界早已沉淀定型的 **杜威十进制分类法（`000`–`900`）**；每个主类内部的 **54 个子领域** 则直接按真实世界的高频问题划分。每个主类均配有兜底的 `overview.md`。

| 分类号 | 主类与兜底总览 | 子领域指南（点击直达） |
| :--- | :--- | :--- |
| **`000`** | **计算与信息**<br>[`overview`](domains/000-computing-information/overview.md) | [`ai-and-machine-learning`](domains/000-computing-information/ai-and-machine-learning.md) · [`computer-systems-and-networks`](domains/000-computing-information/computer-systems-and-networks.md) · [`cybersecurity`](domains/000-computing-information/cybersecurity.md) · [`data-and-databases`](domains/000-computing-information/data-and-databases.md) · [`journalism-and-media`](domains/000-computing-information/journalism-and-media.md) · [`research-and-sources`](domains/000-computing-information/research-and-sources.md) · [`software-engineering`](domains/000-computing-information/software-engineering.md) |
| **`100`** | **哲学与心理学**<br>[`overview`](domains/100-philosophy-psychology/overview.md) | [`ethics`](domains/100-philosophy-psychology/ethics.md) · [`judgment-and-decisions`](domains/100-philosophy-psychology/judgment-and-decisions.md) · [`knowledge-and-evidence`](domains/100-philosophy-psychology/knowledge-and-evidence.md) · [`logic-and-argument`](domains/100-philosophy-psychology/logic-and-argument.md) · [`psychology`](domains/100-philosophy-psychology/psychology.md) |
| **`200`** | **宗教**<br>[`overview`](domains/200-religion/overview.md) | [`study-of-religion`](domains/200-religion/study-of-religion.md) · [`world-religions`](domains/200-religion/world-religions.md) |
| **`300`** | **社会科学**<br>[`overview`](domains/300-social-sciences/overview.md) | [`economics`](domains/300-social-sciences/economics.md) · [`education-and-learning`](domains/300-social-sciences/education-and-learning.md) · [`finance-and-investing`](domains/300-social-sciences/finance-and-investing.md) · [`law`](domains/300-social-sciences/law.md) · [`politics-and-government`](domains/300-social-sciences/politics-and-government.md) · [`sociology-and-culture`](domains/300-social-sciences/sociology-and-culture.md) |
| **`400`** | **语言**<br>[`overview`](domains/400-language/overview.md) | [`language-learning`](domains/400-language/language-learning.md) · [`linguistics`](domains/400-language/linguistics.md) · [`translation`](domains/400-language/translation.md) |
| **`500`** | **自然科学与数学**<br>[`overview`](domains/500-science/overview.md) | [`astronomy`](domains/500-science/astronomy.md) · [`biology`](domains/500-science/biology.md) · [`chemistry`](domains/500-science/chemistry.md) · [`earth-and-climate`](domains/500-science/earth-and-climate.md) · [`ecology-and-environment`](domains/500-science/ecology-and-environment.md) · [`mathematics`](domains/500-science/mathematics.md) · [`physics`](domains/500-science/physics.md) · [`statistics-and-probability`](domains/500-science/statistics-and-probability.md) |
| **`600`** | **技术与应用学科**<br>[`overview`](domains/600-technology/overview.md) | [`accounting`](domains/600-technology/accounting.md) · [`cooking`](domains/600-technology/cooking.md) · [`engineering`](domains/600-technology/engineering.md) · [`home-repair-and-construction`](domains/600-technology/home-repair-and-construction.md) · [`management-and-strategy`](domains/600-technology/management-and-strategy.md) · [`marketing`](domains/600-technology/marketing.md) · [`medicine`](domains/600-technology/medicine.md) · [`medicines-and-pharmacology`](domains/600-technology/medicines-and-pharmacology.md) · [`mental-health`](domains/600-technology/mental-health.md) · [`nutrition-and-fitness`](domains/600-technology/nutrition-and-fitness.md) |
| **`700`** | **艺术与游艺**<br>[`overview`](domains/700-arts-recreation/overview.md) | [`architecture`](domains/700-arts-recreation/architecture.md) · [`design`](domains/700-arts-recreation/design.md) · [`film-and-video`](domains/700-arts-recreation/film-and-video.md) · [`game-design`](domains/700-arts-recreation/game-design.md) · [`music`](domains/700-arts-recreation/music.md) · [`photography`](domains/700-arts-recreation/photography.md) |
| **`800`** | **文学与修辞**<br>[`overview`](domains/800-literature/overview.md) | [`literary-analysis`](domains/800-literature/literary-analysis.md) · [`poetry`](domains/800-literature/poetry.md) · [`storytelling-and-fiction`](domains/800-literature/storytelling-and-fiction.md) · [`writing-and-rhetoric`](domains/800-literature/writing-and-rhetoric.md) |
| **`900`** | **历史与地理**<br>[`overview`](domains/900-history-geography/overview.md) | [`geography`](domains/900-history-geography/geography.md) · [`history`](domains/900-history-geography/history.md) · [`travel`](domains/900-history-geography/travel.md) |

---

## 目录结构与单卡解剖

```text
pathfinder/
├── SKILL.md                      # 路由指南与两级总图（由 Agent 加载）
├── README.md                     # 英文说明文档（保持在模型上下文之外）
├── README.zh-CN.md               # 中文说明文档
├── LICENSE                       # MIT 开源许可证
├── assets/                       # 柔和羽化边缘版画插画
├── examples/                     # One-Shot 实测生成网页（GitHub Pages）
├── scripts/                      # 可选贡献校验脚本
├── tests/                        # 可选校验测试
├── .github/workflows/            # 可选校验 CI
└── domains/
    ├── 000-computing-information/
    │   ├── overview.md           # 无贴切子领域时的主类兜底卡
    │   ├── software-engineering.md
    │   └── ...
    ├── 100-philosophy-psychology/
    └── ...（直至 900-history-geography/）
```

每一份领域心智卡都严格遵循同一套四段式骨架，让 Agent 在一屏之内抓住一门学科的思考姿态：

```markdown
# <Field>
Domain: <所属十大主类之一>
Use for: <一句话说明本卡服务哪类问题>
Related: <一至三个跨学科邻接文件 folder/name>

## Key ideas
- **Term**: 一句话讲清含义及其为何关键。

## Distinctions experts make
- **A vs B**: 一句话切开外行容易混为一谈、但会直接改写结论的区分。

## Named methods
- **Method**: 一句话说明行家在什么场景下调用这一标准方法。

## Classic traps
- 每行一条门外汉最容易踩进去的典型误区。
```

---

## 扩展与贡献规范

欢迎补充高频子领域或打磨现有条目。所有卡片坚守四条写作准则：

1. **字字改写结论**：一个术语只有当“知道它就会改变答案”时，才配占一行。
2. **每条严格一行**：一旦需要整段展开，卡片就正在退化成教科书。
3. **只用行业标准名称**：选用从业者真会敲进搜索框的那个词。
4. **单卡控制在一屏以内（约 350–450 词）**：即使同时串联三张卡片，也给用户手头的任务留出充裕空间。

可选校验：在仓库根目录运行 `python scripts/validate.py`，检查卡片结构、`Related:` 链接与 README 计数。

### 新增子领域的四步

1. 按上方骨架新建 `domains/<folder>/<new-name>.md`。
2. 把 `<new-name>` 登记到 [`SKILL.md`](SKILL.md) 对应主类行，并在最多三个相邻领域的 `Related:` 中建立连接。
3. **目录严格停在两层**：单文件过长时在同一主类下拆成两个并列子领域。
4. 更新 `README.md` 与 `README.zh-CN.md` 的版图表格与计数文案，将新子领域纳入其中。

---

## 能力边界

Pathfinder 专注校准 **思考切面与避坑框架**。具体事实、数据、时效与司法管辖区仍须通过一手信源核查；涉及医疗、法律、税务等高风险事项时，Agent 应明确提示何时需要咨询持牌专业人士。

## 开源许可

本项目基于 [MIT License](LICENSE) 开源发布。
