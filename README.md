# Warm Editorial SVG Diagram

暖纸编辑风 16:9 工程 SVG 图表案例集与自包含 Skill，针对 Gemini 3.8 Flash 的坐标稳定性和约束遵循进行优化。画布采用暖米白、克制的深青绿 / 钢蓝 / 陶土橙配色与 100% 离线系统字体，无需 CDN 或联网资源，适用于技术文档、周报、架构评审和 SRE 排障说明。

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

## 文件结构

- `SKILL.md`：面向 Gemini 3.8 Flash 的完整 Skill 规范。
- `COPY-PASTE-PROMPT.md`：可直接粘贴使用的独立 Prompt。
- `examples/`：4 张完整、自包含 SVG 案例。
- `scripts/generate_examples.py`：可复现生成案例图。
- `scripts/check_overflow.py`：估算文字宽度与卡片 / 画布边界并报告疑似溢出。
