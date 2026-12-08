from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parents[1]
FONT = '-apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'
MONO = 'ui-monospace, SFMono-Regular, Menlo, Consolas, monospace'


def start(title, desc):
    return [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900" role="img" aria-labelledby="title desc">
  <title id="title">{escape(title)}</title>
  <desc id="desc">{escape(desc)}</desc>
  <defs>
    <style>
      text {{ font-family: {FONT}; fill: #17212b; }}
      .muted {{ fill: #475569; }} .subtle {{ fill: #64748b; }} .green {{ fill: #126052; }}
      .blue {{ fill: #2a5c8a; }} .orange {{ fill: #c85a32; }} .amber {{ fill: #b86e1f; }}
      .white {{ fill: #ffffff; }} .mono {{ font-family: {MONO}; }}
      .card {{ fill: #ffffff; stroke: #dfd8c8; stroke-width: 1.4; }}
      .soft-green {{ fill: #f2f8f6; stroke: #dfd8c8; stroke-width: 1.4; }}
      .soft-blue {{ fill: #e8f0f8; stroke: #dfd8c8; stroke-width: 1.4; }}
      .soft-warm {{ fill: #fffaf3; stroke: #e6c69c; stroke-width: 1.4; }}
      .divider {{ stroke: #e2dac9; stroke-width: 1.2; }}
    </style>
    <filter id="shadow" x="-3%" y="-5%" width="106%" height="115%"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#0f2f28" flood-opacity=".06"/></filter>
    <marker id="arrow-green" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="strokeWidth"><path d="M 0 0 L 10 5 L 0 10 z" fill="#126052"/></marker>
    <marker id="arrow-blue" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="strokeWidth"><path d="M 0 0 L 10 5 L 0 10 z" fill="#2a5c8a"/></marker>
  </defs>
  <rect x="0" y="0" width="1600" height="900" fill="#faf7ef"/>''']


def rect(x, y, w, h, fill='card', rx=14, extra=''):
    cls = f' class="{fill}"' if fill in {'card', 'soft-green', 'soft-blue', 'soft-warm'} else f' fill="{fill}"'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"{cls}{extra}/>'


def text(x, y, value, size=16, color='default', weight=400, anchor='start', extra=''):
    cls = f' class="{color}"' if color in {'muted', 'subtle', 'green', 'blue', 'orange', 'amber', 'white', 'mono'} else ''
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}"{cls}{extra}>{escape(value)}</text>'


def line(x1, y1, x2, y2, color='#126052', width=2.2, arrow=True):
    marker = ' marker-end="url(#arrow-green)"' if arrow and color == '#126052' else (' marker-end="url(#arrow-blue)"' if arrow else '')
    return f'<path d="M {x1} {y1} L {x2} {y2}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{marker}/>'


def label(x, y, w, value, color='green'):
    return rect(x, y, w, 25, '#faf7ef', 6) + text(x+w/2, y+17, value, 12, color, 600, 'middle')


def save(name, parts):
    # The reviewed v1 examples are immutable; this generator only adds v2 cases.
    if name.startswith(('01-', '02-', '03-', '04-')):
        return
    parts.append('</svg>')
    (ROOT / 'examples' / name).write_text('\n'.join(parts) + '\n', encoding='utf-8')


# 01 — concise seven-node event-driven architecture, lines first to keep routing behind nodes.
title = '微服务订单异步解耦架构 · 数据流与容错边界'
p = start(title, 'Java 与 Spring Boot 订单平台的异步数据流：入口治理、事务 Outbox、事件总线、下游隔离与观测审计。')
p += [text(52, 56, title, 28, 'green', 700), text(54, 84, 'Java / Spring Boot  ·  事务内可靠发布  ·  可重试、可追踪、可隔离', 15, 'muted')]
p += [line(212, 247, 264, 247), line(447, 247, 500, 247), line(740, 247, 798, 247),
      '<path d="M 1003 247 L 1080 247 L 1080 170 L 1120 170" fill="none" stroke="#126052" stroke-width="2.2" stroke-linejoin="round"/>',
      '<path d="M 1080 247 L 1120 247" fill="none" stroke="#126052" stroke-width="2.2" marker-end="url(#arrow-green)"/>',
      '<path d="M 1080 247 L 1080 324 L 1120 324" fill="none" stroke="#126052" stroke-width="2.2" stroke-linejoin="round"/>',
      '<path d="M 1080 170 L 1120 170" fill="none" stroke="#126052" stroke-width="2.2" marker-end="url(#arrow-green)"/>',
      '<path d="M 1080 324 L 1120 324" fill="none" stroke="#126052" stroke-width="2.2" marker-end="url(#arrow-green)"/>']
p += [label(212, 211, 58, 'HTTPS'), label(446, 211, 54, '鉴权'), label(740, 211, 58, '提交'),
      label(1003, 210, 72, '事件分发')]
p += [rect(52, 192, 160, 110, 'soft-blue', 14, ' filter="url(#shadow)"'), text(72, 224, '客户端请求', 19, 'blue', 700), text(72, 252, '创建订单', 15, 'muted'), text(72, 276, '请求 ID 贯穿链路', 13, 'subtle')]
p += [rect(264, 192, 183, 110, 'card', 14, ' filter="url(#shadow)"'), text(284, 224, 'API 网关', 19, 'green', 700), text(284, 252, '限流 · 鉴权', 15, 'muted'), text(284, 276, '请求校验与路由', 13, 'subtle')]
p += [rect(500, 176, 240, 142, 'soft-green', 14, ' filter="url(#shadow)"'), text(522, 207, '订单服务', 20, 'green', 700), text(522, 237, 'Spring Boot · 参数校验', 14, 'muted'), text(522, 262, 'Redis 幂等键 + MySQL', 14, 'muted'), text(522, 287, '本地事务写入 Outbox', 14, 'muted')]
p += [rect(798, 192, 205, 110, 'soft-blue', 14, ' filter="url(#shadow)"'), text(819, 224, 'Kafka 事件总线', 19, 'blue', 700), text(819, 252, 'Topic 分区 · 消费组', 14, 'muted'), text(819, 276, '失败重试 → DLQ', 14, 'orange', 600)]
p += [rect(1120, 137, 428, 66, 'card', 12, ' filter="url(#shadow)"'), text(1140, 164, '履约服务', 17, 'green', 700), text(1140, 187, '独立消费 · 幂等处理 · 失败重试', 13, 'muted')]
p += [rect(1120, 214, 428, 66, 'card', 12, ' filter="url(#shadow)"'), text(1140, 241, '通知服务', 17, 'green', 700), text(1140, 264, '异步触达 · 限速保护 · 可补偿', 13, 'muted')]
p += [rect(1120, 291, 428, 66, 'card', 12, ' filter="url(#shadow)"'), text(1140, 318, '观测与审计', 17, 'blue', 700), text(1140, 341, 'Trace / 指标 / 审计事件统一关联', 13, 'muted')]
p += [text(52, 410, '架构设计要点', 22, 'green', 700)]
for x, n, head, body1, body2, footer in [
    (52, '01', '幂等防重', '业务键 + 状态约束', '重复投递不重复生效', '唯一业务键 + 状态机守卫'),
    (568, '02', 'Outbox 最终一致', '业务数据与事件同事务', '异步发布，定期补偿', '定时扫表补发 + 死信告警'),
    (1084, '03', '可观测追踪', 'Trace ID 跨服务透传', '指标、日志与审计关联', '指标 / 日志 / Trace 三关联')]:
    p += [rect(x, 432, 464, 220, 'card', 14, ' filter="url(#shadow)"'), text(x+24, 470, n, 14, 'orange', 700), text(x+68, 470, head, 20, 'green', 700),
          text(x+24, 518, body1, 16, 'muted'), text(x+24, 550, body2, 16, 'muted'), '<line x1="%s" y1="580" x2="%s" y2="580" class="divider"/>' % (x+24, x+440),
          text(x+24, 613, footer, 14, 'subtle')]
p += [rect(52, 682, 1496, 112, '#126052', 14), text(80, 728, '可靠异步的关键：', 18, 'white', 700),
      text(80, 762, '事务边界内落库，事务边界外投递；以幂等、重试、DLQ 与追踪构成可恢复闭环。', 17, 'white', 500)]
save('01-architecture-dataflow.svg', p)


# 02 — staged read-only decision route, explicit evidence tiers and change gate.
title = '线上接口 RT 飙升 · 5 分钟只读分层排障路径'
p = start(title, '先只读采集证据，依次检查接入层、应用层与依赖层，再按已确认、疑似、已排除收敛结论。')
p += [text(52, 56, title, 28, 'green', 700), text(54, 84, 'SRE 快速分层  ·  证据先行  ·  未授权不变更', 15, 'muted')]
p += [rect(52, 105, 1496, 54, 'soft-warm', 12), text(76, 139, '纪律：先只读后变更', 17, 'amber', 700), text(330, 139, '固定时间窗与影响范围；先比对基线，再保留命令输出、时间戳和请求样本。', 15, 'muted')]
p += [line(245, 343, 284, 343), line(525, 343, 565, 343), line(806, 343, 846, 343), line(1087, 343, 1127, 343)]
p += [label(240, 307, 50, '信号'), label(524, 307, 50, '分层'), label(805, 307, 50, '证据'), label(1086, 307, 50, '归类')]
# Input observation
p += [rect(52, 202, 193, 282, 'soft-blue', 14, ' filter="url(#shadow)"'), text(74, 240, '入口异常信号', 19, 'blue', 700), text(74, 283, '• P95 / P99 上升', 14, 'muted'), text(74, 319, '• 5xx 与超时增加', 14, 'muted'), text(74, 355, '• 单接口或全站异常', 14, 'muted'), text(74, 391, '• 异常时段与时长', 14, 'muted'), text(74, 444, '记录请求 ID 与时间窗', 13, 'subtle')]
# Three investigative layers
layers = [
    (284, '01  接入层', '网关 / DNS / LB', '比对路由与健康检查', '查看延迟、5xx 分布', '只读指标与访问日志', '核对 Ingress / LB 延迟分布', 'blue'),
    (565, '02  应用层', 'JVM / 线程池 / 锁', '核对 GC 与停顿时间', '查看队列、活跃线程', '线程转储需先授权', '核对 GC 停顿与线程池水位', 'green'),
    (846, '03  依赖层', 'SQL / Redis / 下游', '慢 SQL 与连接池等待', '热 Key、超时与重试', '定位调用链与依赖', '核对慢 SQL 与连接池等待', 'orange')]
for x, head, scope, a, b, c, clue, accent in layers:
    fill = 'soft-blue' if accent == 'blue' else ('soft-green' if accent == 'green' else 'soft-warm')
    color = accent
    p += [rect(x, 202, 241, 282, fill, 14, ' filter="url(#shadow)"'), text(x+20, 240, head, 18, color, 700), text(x+20, 277, scope, 14, 'muted', 600),
          '<line x1="%d" y1="294" x2="%d" y2="294" class="divider"/>' % (x+20, x+221),
          text(x+20, 330, a, 13, 'muted'), text(x+20, 365, b, 13, 'muted'), text(x+20, 400, c, 13, 'muted'), text(x+20, 448, clue, 13, 'subtle')]
# Evidence outcome
p += [rect(1127, 202, 421, 282, 'card', 14, ' filter="url(#shadow)"'), text(1151, 240, '分级结论卡', 19, 'green', 700)]
for y, name, color, expl in [(286, '已确认', 'green', '有重复证据，可定位影响范围'), (350, '疑似', 'amber', '存在相关性，需补充验证'), (414, '已排除', 'blue', '证据不支持，记录排除依据')]:
    p += [rect(1151, y-24, 110, 34, '#f2f8f6' if color == 'green' else ('#fffaf3' if color == 'amber' else '#e8f0f8'), 8), text(1206, y, name, 13, color, 700, 'middle'), text(1280, y, expl, 13, 'muted')]
p += [rect(52, 554, 1496, 101, 'card', 14, ' filter="url(#shadow)"'), text(76, 590, '5 分钟内输出', 17, 'green', 700), text(76, 622, '影响面  ·  时间线  ·  已收集证据  ·  当前结论级别  ·  下一步只读验证', 15, 'muted')]
p += [rect(52, 699, 1496, 98, 'soft-warm', 14), text(76, 739, '止血与回滚门禁', 18, 'amber', 700), text(330, 739, '先止血再根治；任何变更前确认授权、影响、回滚步骤与观测指标。', 15, 'muted'), text(330, 770, '无明确授权时保持只读，升级给值班负责人决策。', 14, 'subtle')]
save('02-troubleshooting-decision.svg', p)


# 03 — top-line KPIs and balanced before/after cards.
title = '同步直连 vs 事件驱动异步化 · 架构演进对比'
p = start(title, '对比同步强耦合与事件驱动异步化：展示延迟、吞吐、故障隔离及回滚收益，并明确迁移门禁。')
p += [text(52, 56, title, 28, 'green', 700), text(54, 84, '目标：解耦慢依赖与业务请求  ·  结果以压测与灰度数据复核', 15, 'muted')]
kpis = [(52, 'P99 延迟', '1,280ms → 145ms', 'blue'), (430, '峰值吞吐', '800 → 4,500 QPS', 'green'), (808, '下游故障隔离', '级联雪崩 → 独立重试', 'orange'), (1186, '回滚耗时', '< 2 分钟灰度切回', 'amber')]
for x, label_text, value, accent in kpis:
    color = {'blue':'#2a5c8a','green':'#126052','orange':'#c85a32','amber':'#b86e1f'}[accent]
    p += [rect(x, 112, 362, 112, 'card', 14, ' filter="url(#shadow)"'), rect(x, 112, 8, 112, color, 4), text(x+28, 145, label_text, 14, 'muted', 600), text(x+28, 187, value, 21, accent, 700)]
p += [text(52, 272, '改造前 · 同步强耦合痛点', 21, 'orange', 700), text(825, 272, '改造后 · 异步解耦收益', 21, 'green', 700)]
left = [(1, '请求链路串行等待', '订单请求同步调用库存、履约与通知；总耗时被最慢依赖拖长。', '高延迟向上游传播'),
        (2, '故障互相放大', '下游变慢占满线程与连接池，重试叠加后引发级联拥塞。', '共享资源形成放大器'),
        (3, '变更回滚困难', '调用关系紧耦合，发布与回滚窗口长，故障定位依赖人工串查。', '恢复路径不够独立')]
right = [(1, '事件快速落库', '请求只完成本地事务与 Outbox 写入；投递由后台异步完成。', '前台链路更短'),
         (2, '消费隔离与恢复', '消费组独立扩缩容；重试、DLQ 与幂等处理限制故障范围。', '失败可重放补偿'),
         (3, '小步灰度切换', '按流量逐步启用新链路，监控对账差异，保留快速切回开关。', '回滚边界可验证')]
for x, items, accent in [(52,left,'orange'),(825,right,'green')]:
    for i, (n, head, body, foot) in enumerate(items):
        y = 294 + i*139
        p += [rect(x, y, 723, 124, 'card' if accent == 'orange' else 'soft-green', 13, ' filter="url(#shadow)"'), rect(x, y, 7, 124, '#c85a32' if accent == 'orange' else '#126052', 4),
              rect(x+22, y+20, 34, 34, '#faeedd' if accent == 'orange' else '#e6f2ef', 17), text(x+39, y+43, str(n), 15, accent, 700, 'middle'),
              text(x+74, y+43, head, 17, 'orange' if accent == 'orange' else 'green', 700), text(x+74, y+75, body, 13, 'muted'), text(x+74, y+103, foot, 12, 'subtle')]
p += [rect(52, 750, 1496, 88, '#126052', 14), text(78, 786, '迁移门禁', 17, 'white', 700), text(230, 786, '双写灰度 → 对账校验 → 分批切流', 16, 'white', 600), text(230, 815, '任一关键指标越界即暂停并按预案回滚；先证明一致性，再扩大流量。', 14, 'white')]
save('03-before-after-comparison.svg', p)


# 04 — reusable weekly dashboard with four KPI cards, delivery cards and right-side resource panels.
title = '平台工程周度交付与稳定性简报（模板）'
p = start(title, '平台工程周报模板：展示交付、SLA、变更成功率、风险、工时资源分布与下周排期。')
p += [text(52, 56, title, 28, 'green', 700), text(54, 84, '周度摘要  ·  指标口径与统计周期按团队约定填写', 15, 'muted')]
kpis = [(52,'周度交付','8 项','green'), (430,'核心 SLA','99.96%','blue'), (808,'变更成功率','100%','green'), (1186,'待决策风险','2 项','amber')]
for x, lab, val, accent in kpis:
    col = {'green':'#126052','blue':'#2a5c8a','amber':'#b86e1f'}[accent]
    p += [rect(x, 112, 362, 98, 'card', 14, ' filter="url(#shadow)"'), rect(x, 112, 8, 98, col, 4), text(x+28, 147, lab, 14, 'muted', 600), text(x+28, 187, val, 27, accent, 700)]
p += [text(52, 252, '01 · 本周关键交付', 20, 'green', 700), text(1014, 252, '02 · 工时 / 资源分布与风险看板', 19, 'green', 700)]
items = [
    ('服务可靠性基线', '补齐核心链路 SLI、错误预算与告警阈值。', '稳定性'),
    ('发布流水线提速', '缓存构建依赖并并行化独立测试阶段。', '交付效率'),
    ('观测链路贯通', '统一 Trace 字段，缩短跨服务定位路径。', '可观测'),
    ('容量与回滚演练', '验证扩容边界，演练灰度中止与快速回切。', '韧性')]
for i,(head, body, tag) in enumerate(items):
    y = 270 + i*122
    p += [rect(52, y, 932, 112, 'card', 12, ' filter="url(#shadow)"'), rect(52, y, 7, 112, '#126052' if i in (0,2) else '#2a5c8a', 4),
          text(76, y+34, head, 16, 'green', 700), text(76, y+66, body, 13, 'muted'), rect(810, y+20, 146, 28, '#e6f2ef' if i in (0,2) else '#e8f0f8', 14), text(883, y+39, tag, 12, 'green' if i in (0,2) else 'blue', 600, 'middle')]
# Resource card with static progress bars
p += [rect(1014, 270, 534, 230, 'card', 12, ' filter="url(#shadow)"'), text(1036, 302, '工时投入 · 按计划估算', 15, 'green', 700)]
for i,(lab,pct,col) in enumerate([('交付建设',52,'#126052'),('稳定性治理',30,'#2a5c8a'),('协作支持',18,'#b86e1f')]):
    y=342+i*49
    p += [text(1036,y,lab,13,'muted'), text(1523,y,f'{pct}%',12,'subtle',600,'end'), rect(1036,y+10,490,10,'#edf1ee',5), rect(1036,y+10,int(4.9*pct),10,col,5)]
p += [text(1036, 486, '口径：投入占本周可用工程工时比例', 12, 'subtle')]
p += [rect(1014, 520, 534, 115, 'soft-warm', 12), text(1036, 552, '预警提示 · 2 项待决策', 15, 'amber', 700), text(1036, 582, '容量余量接近阈值；依赖升级窗口待确认。', 13, 'muted'), text(1036, 610, '负责人 / 截止时间：按团队流程补充', 12, 'subtle')]
p += [rect(1014, 655, 534, 93, 'soft-blue', 12), text(1036, 684, '下周排期摘要', 15, 'blue', 700), text(1036, 712, '先完成容量验证，再推进一项低风险灰度。', 13, 'muted'), text(1036, 735, '预留回归与复盘时段。', 12, 'subtle')]
p += [rect(52, 772, 1496, 86, '#e6f2ef', 14), text(800, 808, '本周复盘与下周最小第一步', 17, 'green', 700, 'middle'), text(800, 837, '确认关键风险责任人；下周先跑完容量验证并记录基线。', 14, 'muted', 400, 'middle')]
save('04-weekly-briefing-dashboard.svg', p)

# Generate only the two new v2.0 cases; the reviewed 01–04 files are write-protected.
from generate_v2 import *
