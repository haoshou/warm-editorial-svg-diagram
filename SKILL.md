---
name: warm-editorial-svg-diagram
description: 生成暖纸编辑风、16:9、离线可用的工程 SVG 图表；当用户要求架构图、数据流图、SRE 排障图、方案对比、周报仪表盘，或 asks for warm editorial SVG diagrams, architecture/data-flow visuals, troubleshooting flows, before/after comparisons, or weekly dashboards 时触发。专为 Gemini 3.8 Flash 的坐标稳定性与指令遵循优化。
---

# 暖纸编辑风 × ByteByteGo 工程 SVG Skill v2.0

面向 Gemini 3.8 Flash：用固定网格和安全区，先规划坐标、后写 SVG；宁可减少装饰，也不允许溢出、交叉或信息丢失。输出应可直接保存为独立 `.svg` 文件并离线打开。

## 设计哲学

- 暖宣纸底色、克制三色、清晰留白；优先可读性与信息层级。
- 采用深青绿（主线/稳定方案）、钢蓝（数据/技术）、陶土橙或琥珀（风险/强调）。同一图中主色不超过三种，灰阶不计。
- 拒绝暗黑底、荧光渐变、玻璃拟态、无意义图标、过多阴影及“AI 科技感”装饰。
- 100% 自包含：仅 SVG 原生形状与离线系统字体；不使用 CDN、脚本、图片链接或 `<foreignObject>`。
- 16:9 固定画布 `1600 × 900`。内容必须落入安全区 `x=44..1556`、`y=28..874`。

## 色彩 Token

| 用途 | Token |
| --- | --- |
| 画布暖米白 | `#faf7ef` |
| 卡片 / 卡片边框 | `#ffffff` / `#dfd8c8` |
| 主色深青绿 / 浅底 | `#126052` / `#e6f2ef`、`#f2f8f6` |
| 次色钢蓝 / 浅底 | `#2a5c8a` / `#e8f0f8` |
| 强调陶土橙 / 琥珀 | `#c85a32` / `#b86e1f` |
| 强调浅底 / 预警边框 | `#fffaf3` / `#faeedd` / `#e6c69c` |
| 正文 / 次正文 / 辅助 | `#17212b` / `#475569` / `#64748b` |
| 分割线 | `#e2dac9` |

卡片边框 `stroke-width="1.4"`，圆角 `rx="12"` 或 `14`。轻影仅用：`<feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0f2f28" flood-opacity=".06"/>`。

## 可直接复用的 SVG 基础片段

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900"
     viewBox="0 0 1600 900" role="img" aria-labelledby="title desc">
  <title id="title">图表标题</title>
  <desc id="desc">用一句话说明图表主题和主要信息。</desc>
  <defs>
    <style>
      text { font-family: -apple-system, BlinkMacSystemFont, "PingFang SC",
        "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif;
        fill: #17212b; }
      .muted { fill: #475569; }
      .subtle { fill: #64748b; }
      .green { fill: #126052; }
      .blue { fill: #2a5c8a; }
      .orange { fill: #c85a32; }
      .card { fill: #ffffff; stroke: #dfd8c8; stroke-width: 1.4; }
      .divider { stroke: #e2dac9; stroke-width: 1.2; }
    </style>
    <filter id="shadow" x="-3%" y="-5%" width="106%" height="115%">
      <feDropShadow dx="0" dy="2" stdDeviation="3"
        flood-color="#0f2f28" flood-opacity=".06"/>
    </filter>
    <marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="5"
      orient="auto" markerUnits="strokeWidth">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#126052"/>
    </marker>
  </defs>
  <rect x="0" y="0" width="1600" height="900" fill="#faf7ef"/>
  <!-- 先放连线，再放卡片，最后放文字。 -->
</svg>
```

等宽文字按需单独指定：`font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"`。不要依赖未安装字体；以上为离线系统字体回退栈。

## 4 大固定骨架坐标蓝图

所有坐标均为 1600×900 画布内绝对坐标。标题建议 `x=52, y=54, font-size=28`；副标题 `x=54, y=84, font-size=15`。图表内容右边不超过 `1556`，底边不超过 `874`。坐标可少量缩减，不得扩出安全区。

### 1. 架构数据流

- 标题区：`y=42..96`；主流程区：`y=125..385`；设计要点卡：`y=420..660`；结论条：`y=682..800`。
- 主链最多 5 个节点：入口 `x=52,w=160` → 网关 `x=264,w=183` → 服务 `x=500,w=240` → 消息总线 `x=798,w=205` → 下游区 `x=1082,w=464`。
- 下游区可竖排 2–3 个子卡，每张高 `66–74`；分支使用水平/垂直直线，先布线后画卡片。
- 设计要点用 3 张等宽卡：`x=52/568/1084`、`w=464`、`y=432`、`h=220`。底部结论条 `x=52,w=1496`。
- 一个图中主节点总数 ≤9；数据库、缓存、队列可作节点或服务内注释，但不重复表达。

### 2. 分层排障树

- 标题区 `y=42..96`；纪律提示条 `x=52,y=105,w=1496,h=54`。
- 五阶段横向骨架：入口 `x=52,w=193`；接入层 `x=284,w=241`；应用层 `x=565,w=241`；依赖层 `x=846,w=241`；结论 `x=1127,w=421`。主卡统一 `y=202,h=282`。
- 阶段间箭头沿卡片中线走，不穿卡；层内最多 3–4 条只读证据。可在卡片之间用正交折线分支，不使用斜线。
- 证据结论卡放右侧，固定分为「已确认 / 疑似 / 已排除」三档，每档都写证据状态或下一步。
- 结果摘要条 `x=52,y=554,w=1496,h=101`；止血与回滚门禁 `x=52,y=699,w=1496,h=98`。

### 3. 双栏方案对比

- KPI 行：4 卡 `x=52/430/808/1186`，每张 `w=362,h=112,y=112`；标题和数值不换行时先按字宽检查。
- 双栏标题基线 `y=272`；左栏 `x=52,w=723`；右栏 `x=825,w=723`。
- 每栏 3 张编号卡，首卡 `y=294`，垂直间距 `139`，每张 `h=124`；左右使用同一编号和高度方便比较。
- 收口迁移门禁横幅 `x=52,y=750,w=1496,h=88`。迁移顺序写成可执行门禁，例如「双写灰度 → 对账校验 → 分批切流」。

### 4. KPI + 双栏周报仪表盘

- KPI 行同方案对比：`x=52/430/808/1186`、`w=362`、`y=112`、`h=98`。
- 左栏 `x=52,w=932`；右栏 `x=1014,w=534`。分栏标题基线 `y=252`。
- 左侧交付卡 4 张：`y=270` 起、间距 `111`、每张 `h=96`；左彩条、短标题、单行描述、右侧胶囊标签。
- 左侧 4 张交付卡从 `y=270` 开始，纵向铺排至底边约 `y=748`；右侧资源分布卡 `x=1014,y=270,w=534,h=230`，预警卡 `y=520,h=115`，下周摘要卡 `y=655,h=93`，三张统计卡底边也对齐至 `y=748` 左右。
- 全宽居中聚焦收口横幅：`x=52,y=772,w=1496,h=86`；内容聚焦本周复盘与下周最小第一步。

## ByteByteGo 结构增强四件套（v2.0）

以下结构只增强信息架构，不改变暖纸 Token、离线系统字体、零 `<foreignObject>`、零外链和 1600×900 安全区。图标统一为 24×24，优先使用直线、矩形和椭圆，禁止复杂贝塞尔装饰。

### 1. 六枚基础设施 `<symbol>` 图标

将下面片段放入 `<defs>`，节点中以 `<use href="#ico-client" x="..." y="..." width="24" height="24"/>` 调用；其他图标替换对应 ID。

```xml
<symbol id="ico-client" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2" fill="none" stroke="#126052" stroke-width="1.8"/><line x1="3" y1="8" x2="21" y2="8" stroke="#126052" stroke-width="1.8"/></symbol>
<symbol id="ico-gateway" viewBox="0 0 24 24"><path d="M12 2.5 20 5.5v5.8c0 5-3.3 8.5-8 10.2-4.7-1.7-8-5.2-8-10.2V5.5z" fill="none" stroke="#126052" stroke-width="1.8"/><path d="M8 12h8" stroke="#126052" stroke-width="1.8"/></symbol>
<symbol id="ico-service" viewBox="0 0 24 24"><rect x="3" y="3.5" width="18" height="7" rx="1.5" fill="none" stroke="#126052" stroke-width="1.7"/><rect x="3" y="13.5" width="18" height="7" rx="1.5" fill="none" stroke="#126052" stroke-width="1.7"/><circle cx="6.5" cy="7" r="1" fill="#126052"/><circle cx="6.5" cy="17" r="1" fill="#126052"/></symbol>
<symbol id="ico-db" viewBox="0 0 24 24"><ellipse cx="12" cy="5" rx="8" ry="3" fill="none" stroke="#126052" stroke-width="1.7"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3" fill="none" stroke="#126052" stroke-width="1.7"/></symbol>
<symbol id="ico-cache" viewBox="0 0 24 24"><path d="M13.5 2.5 5.5 13h5l-1 8.5L18.5 10h-5z" fill="none" stroke="#2a5c8a" stroke-width="1.9" stroke-linejoin="round"/></symbol>
<symbol id="ico-queue" viewBox="0 0 24 24"><path d="M2 12h20" fill="none" stroke="#2a5c8a" stroke-width="1.7"/><rect x="5" y="7" width="3" height="10" rx=".6" fill="#e8f0f8" stroke="#2a5c8a" stroke-width="1.4"/><rect x="11" y="7" width="3" height="10" rx=".6" fill="#e8f0f8" stroke="#2a5c8a" stroke-width="1.4"/><rect x="17" y="7" width="3" height="10" rx=".6" fill="#e8f0f8" stroke="#2a5c8a" stroke-width="1.4"/></symbol>
```

### 2. 三态 `<marker>` 连线

```xml
<marker id="arrow-sync" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="strokeWidth"><path d="M0 0 10 5 0 10z" fill="#126052"/></marker>
<marker id="arrow-async" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="strokeWidth"><path d="M0 0 10 5 0 10z" fill="#2a5c8a"/></marker>
<marker id="arrow-alert" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="strokeWidth"><path d="M0 0 10 5 0 10z" fill="#c85a32"/></marker>
```

- 同步主链 / 写路径 / 放量：`stroke="#126052" stroke-width="2.2"`，实线，`marker-end="url(#arrow-sync)"`。
- 异步事件 / 缓存读写 / 旁路观测：`stroke="#2a5c8a" stroke-width="2" stroke-dasharray="6,4"`，用 `arrow-async`。
- 异常降级 / DLQ / 自动回滚：`stroke="#c85a32" stroke-width="2" stroke-dasharray="5,3"`，用 `arrow-alert`。
- 连线全程正交；双向用两条平行线或分开的回环，不把两枚箭头叠在一个端点。

### 3. 编号步进圆点

每步使用实心圆 `r="11"`，同步 / 异步 / 异常分别用 `#126052` / `#2a5c8a` / `#c85a32`，并叠加居中白色粗体数字：`font-size="11.5" font-weight="700" text-anchor="middle"`。圆点贴近连线或卡片顶部步骤位，但与箭头线保持至少 12px 净距；数字旁配不超过 8 字的暖纸底衬标签。步号全图唯一，分支可用 `7A / 7B`。

### 4. 虚线分区 / 泳道

分区容器用透明或浅色柔底、`stroke="#cfc7b6" stroke-width="1.4" stroke-dasharray="6,4" rx="14"`。左上角放紧凑标签胶囊，容器标题不得挤入节点内容。区块间留至少 16px；泳道节点居中排列，跨泳道交接只走空白间隙，不穿卡片。

## 新增固定骨架（5–6）

### 5. 步进分层架构图（1600×900）

- 标题 / 副标题在 `y=48..84`，右上三态图例 `x=960,y=48,w=588,h=38`；主图分区统一 `y=114,h=488`。
- 入口层 `x=48,w=320`，核心域 `x=398,w=422`，存储 / 异步层 `x=850,w=702`；节点先排布，随后布正交线，最后放编号徽章和底衬标签。
- 典型节点：左列客户端在 `y≈174`、网关在 `y≈398`；核心服务 `x≈470,y≈190`、缓存 `x≈480,y≈390`；数据库 / 队列列 `x≈884`，消费者 / DLQ 列 `x≈1200`。
- 步骤 `1..6` 分别表达 HTTPS、网关治理、缓存查写、主库回源、异步队列、死信隔离。底部三张要点卡 `x=48/556/1064,y=624,w=486,h=132`；收口条 `x=48,y=776,w=1502,h=86`。

### 6. 三层水平泳道流水线（1600×900）

- 图例仍在 `x=960,y=48,w=588,h=38`；泳道容器 `x=198,w=1354`，三行 `y=116/329/542`，各 `h=190`，左侧阶段牌 `x=48,w=138`。
- CI 与 CD 每行 3 卡：`x=225/660/1095`，卡片 `w=330,h≈102`；卡内左上编号圆点，右上放图标，连线穿越卡间留白。
- SRE 行左侧门禁卡 `x=228,y=584,w=350,h=104`，右侧放量 / 回滚结果卡 `x=960,y=560/648,w=480,h=74`；从上行进入门禁的折线只经过泳道间空隙。
- 结论横幅 `x=48,y=756,w=1504,h=104`。按指标门禁明确 100% 放量与自动回滚双结果，不把它们画成串行步骤。

## Flash 防爆框硬约束表

下表为**每一行纯中文文字**的保守最大字符数，已留约 25% 余量。计算假设每个中文字宽 `fontSize × 1.05`，卡片左右至少各留 24px；数字、英文、标点也要计宽，混排时按实际估算而不能套满中文上限。

| 卡片宽度 | 12px | 13px | 15px | 18px |
| ---: | ---: | ---: | ---: | ---: |
| 360px | 18 字 | 17 字 | 14 字 | 12 字 |
| 540px | 35 字 | 33 字 | 29 字 | 23 字 |
| 720px | 48 字 | 45 字 | 42 字 | 34 字 |
| 940px | 63 字 | 60 字 | 56 字 | 47 字 |
| 1512px | 104 字 | 100 字 | 92 字 | 77 字 |

强制分行规则：

1. 一行只表达一个语义单元；接近上限时提前断行，不把长句缩成小字。
2. 卡片文字右侧至少留 `24px`；左侧内边距至少 `20px`；标签胶囊额外预留左右 `12px`。
3. 标题常用 17–22px，正文 13–16px，辅助信息 12–13px；不要为了塞字低于 12px。
4. 估算混排宽度：中文字 `fontSize×1.05`；ASCII 英数 `fontSize×0.62`。标点按相邻字宽保守计，空格不计或按半个英文字符计。
5. 用 `<tspan x="..." dy="...">` 或多个 `<text>` 主动换行；SVG `<text>` 不会自动折行。
6. 每个标签、胶囊、KPI 数值单独检查，不能只检查卡片正文。

## 连线 5 条铁律

1. 只走正交水平/垂直线，或圆角直角折线；禁止斜穿画面、曲线绕行和自由手绘线。
2. 连线标签必须配不透明 `#faf7ef` 或 `#ffffff` 矩形底衬，确保线不会穿过文字。
3. 绘制层级固定：背景 → 连线 → 标签底衬/卡片 → 文字；箭头不得压文字。
4. 连线只连接目标节点边缘，绝不穿越非端点卡片；复杂分支先重排节点，不靠叠线遮掩。
5. 箭头统一用 `<marker>` 实心小箭头，`marker-end="url(#arrow)"`；线宽常用 2–2.5px。

## 输出前强制自检 6 条

1. **XML**：所有 `&`、`<`、`>` 文本字符正确转义为 `&amp;`、`&lt;`、`&gt;`；文档有闭合标签。
2. **安全与离线**：不存在 `<foreignObject>`、脚本、外链资源、CDN 或在线字体。
3. **字体**：仅使用系统字体栈；无导入字体、Base64 字体或联网字体引用。
4. **几何**：估算每行文字宽度，卡片内右留 ≥24px；无文字、线条、阴影溢出或相互重叠。
5. **边界**：所有有意义的内容位于 `x=44..1556`、`y=28..874`；标题、标注、箭头、胶囊都算内容。
6. **完整性**：标题、图例、关键步骤、异常/回滚边界和结论齐全；不为省空间删掉用户要求的信息。

若任何一项不确定，先减少文字、拆分卡片或重排坐标，再输出。优先交付完整 SVG 源码；用户要求时可同时给出标题、说明和 PNG 预览。