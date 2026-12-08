# Warm Editorial × ByteByteGo SVG Diagrams v2.0

暖纸编辑风 × ByteByteGo 信息架构融合版 16:9 工程 SVG 图表案例集与自包含 Skill，针对 Gemini 3.8 Flash 的坐标稳定性和约束遵循优化。采用暖纸配色、同步 / 异步 / 异常三态连线、编号步进、虚线分层与泳道，配合离线系统字体；无 CDN、外链或 `<foreignObject>`，适用于架构评审、发布流水线、周报和 SRE 排障说明。

## 快速使用

1. **公司电脑免安装**：打开 [`COPY-PASTE-PROMPT.md`](COPY-PASTE-PROMPT.md)，点击页面右上角 **Copy raw file**，粘贴到 Gemini 3.8 Flash 的 System Instruction、Gem 或对话第一条消息。
2. **本地 Agent 导入**：将 [`SKILL.md`](SKILL.md) 放入 Agent 的 Skill 目录，按其 frontmatter 的 `name` 调用；规范、布局坐标与防溢出检查均自包含。
3. **提供内容并验收**：用下方模板之一描述数据，要求输出完整 `.svg`；需要位图预览时再用本机工具渲染 SVG。可参考 [`scripts/generate_examples.py`](scripts/generate_examples.py) 和 [`scripts/check_overflow.py`](scripts/check_overflow.py) 生成与检查示例。

## 案例预览

### 01 · 微服务订单异步解耦架构

适用于架构评审、订单事件流说明和容错边界沟通；展示网关、订单服务、Outbox、Kafka 与隔离消费。

![微服务订单异步解耦架构](examples/01-architecture-dataflow.svg)

### 02 · 线上接口 RT 飙升排障路径

适用于值班手册与 SRE 排障演练；从入口信号按接入层、应用层、依赖层只读收集证据，并将结论分级。

![线上接口 RT 飙升排障路径](examples/02-troubleshooting-decision.svg)

### 03 · 同步直连与事件驱动异步化对比

适用于方案评审、技术债治理和迁移沟通；以 KPI 和左右栏对照呈现收益、风险与切流门禁。

![同步直连与事件驱动异步化对比](examples/03-before-after-comparison.svg)

### 04 · 平台工程周度交付与稳定性简报

适用于团队周报和工程管理复盘；展示交付、SLA、资源投入、待决策风险与下一周安排。

![平台工程周度交付与稳定性简报](examples/04-weekly-briefing-dashboard.svg)

### 05 · 高并发商品查询与下单步进架构

Cache-Aside 读路径与异步削峰写路径分层展示，编号追踪 6 步主链，并标出 Outbox、重试与 DLQ 边界。

![高并发商品查询与下单步进架构](examples/05-system-design-step-flow.svg)

### 06 · Kubernetes CI/CD 灰度发布与自动回滚

CI、CD、SRE 三层水平泳道；以量化指标门禁分流到逐步放量或 30 秒自动回滚。

![Kubernetes CI/CD 灰度发布与自动回滚](examples/06-cicd-swimlane-pipeline.svg)

## 文件结构

- `SKILL.md`：面向 Gemini 3.8 Flash 的完整 Skill 规范。
- `COPY-PASTE-PROMPT.md`：可直接粘贴使用的独立 Prompt。
- `examples/`：6 张完整、自包含 SVG 案例（01–04 已验收定稿，05–06 展示 ByteByteGo 步进架构与泳道）。
- `scripts/generate_examples.py`：可复现生成案例图。
- `scripts/check_overflow.py`：估算文字宽度与卡片 / 画布边界并报告疑似溢出。
