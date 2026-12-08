from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FONT = '-apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif'

ICONS = '''
    <symbol id="ico-client" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2" fill="none" stroke="#126052" stroke-width="1.8"/><line x1="3" y1="8" x2="21" y2="8" stroke="#126052" stroke-width="1.8"/><circle cx="6" cy="6" r=".7" fill="#126052"/><circle cx="9" cy="6" r=".7" fill="#126052"/></symbol>
    <symbol id="ico-gateway" viewBox="0 0 24 24"><path d="M12 2.5 20 5.5v5.8c0 5-3.3 8.5-8 10.2-4.7-1.7-8-5.2-8-10.2V5.5z" fill="none" stroke="#126052" stroke-width="1.8" stroke-linejoin="round"/><path d="M8 12h8" stroke="#126052" stroke-width="1.8"/></symbol>
    <symbol id="ico-service" viewBox="0 0 24 24"><rect x="3" y="3.5" width="18" height="7" rx="1.5" fill="none" stroke="#126052" stroke-width="1.7"/><rect x="3" y="13.5" width="18" height="7" rx="1.5" fill="none" stroke="#126052" stroke-width="1.7"/><circle cx="6.5" cy="7" r="1" fill="#126052"/><circle cx="6.5" cy="17" r="1" fill="#126052"/><line x1="10" y1="7" x2="18" y2="7" stroke="#126052" stroke-width="1.5"/><line x1="10" y1="17" x2="18" y2="17" stroke="#126052" stroke-width="1.5"/></symbol>
    <symbol id="ico-db" viewBox="0 0 24 24"><ellipse cx="12" cy="5" rx="8" ry="3" fill="none" stroke="#126052" stroke-width="1.7"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3" fill="none" stroke="#126052" stroke-width="1.7"/></symbol>
    <symbol id="ico-cache" viewBox="0 0 24 24"><path d="M13.5 2.5 5.5 13h5l-1 8.5L18.5 10h-5z" fill="none" stroke="#2a5c8a" stroke-width="1.9" stroke-linejoin="round"/></symbol>
    <symbol id="ico-queue" viewBox="0 0 24 24"><path d="M2 12h20" fill="none" stroke="#2a5c8a" stroke-width="1.7"/><rect x="5" y="7" width="3" height="10" rx=".6" fill="#e8f0f8" stroke="#2a5c8a" stroke-width="1.4"/><rect x="11" y="7" width="3" height="10" rx=".6" fill="#e8f0f8" stroke="#2a5c8a" stroke-width="1.4"/><rect x="17" y="7" width="3" height="10" rx=".6" fill="#e8f0f8" stroke="#2a5c8a" stroke-width="1.4"/></symbol>'''


def start(title, desc):
    return [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900" role="img" aria-labelledby="title desc">
  <title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>
  <defs>
    <style>text {{ font-family: {FONT}; fill:#17212b; }} .muted {{fill:#475569}} .subtle {{fill:#64748b}} .green {{fill:#126052}} .blue {{fill:#2a5c8a}} .orange {{fill:#c85a32}} .amber {{fill:#b86e1f}} .white {{fill:#fff}} .card {{fill:#fff;stroke:#dfd8c8;stroke-width:1.4}}</style>
    <marker id="arrow-sync" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="strokeWidth"><path d="M0 0 10 5 0 10z" fill="#126052"/></marker>
    <marker id="arrow-async" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="strokeWidth"><path d="M0 0 10 5 0 10z" fill="#2a5c8a"/></marker>
    <marker id="arrow-alert" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="strokeWidth"><path d="M0 0 10 5 0 10z" fill="#c85a32"/></marker>
{ICONS}
  </defs><rect x="0" y="0" width="1600" height="900" fill="#faf7ef"/>''']


def text(x, y, value, size=14, color='muted', weight=400, anchor='start'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" class="{color}">{escape(value)}</text>'


def rect(x, y, w, h, fill='#fff', stroke='#dfd8c8', rx=12, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.4"{extra}/>'


def use(icon, x, y):
    return f'<use href="#{icon}" x="{x}" y="{y}" width="24" height="24"/>'


def badge(cx, cy, number, color='#126052'):
    return f'<circle cx="{cx}" cy="{cy}" r="11" fill="{color}"/><text x="{cx}" y="{cy+4}" font-size="11.5" font-weight="700" text-anchor="middle" fill="#ffffff">{escape(str(number))}</text>'


def line(d, kind='sync', end=True):
    color, width, dash, marker = {
        'sync': ('#126052', '2.2', '', 'arrow-sync'),
        'async': ('#2a5c8a', '2', '6,4', 'arrow-async'),
        'alert': ('#c85a32', '2', '5,3', 'arrow-alert'),
    }[kind]
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ''
    marker_attr = f' marker-end="url(#{marker})"' if end else ''
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{dash_attr}{marker_attr}/>'


def region(x, y, w, h, label_text):
    label_w = max(100, 13 * len(label_text) + 24)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fffdf8" fill-opacity=".35" stroke="#cfc7b6" stroke-width="1.4" stroke-dasharray="6,4"/>'
            + rect(x+14, y+10, label_w, 25, '#faf7ef', '#cfc7b6', 8)
            + text(x+14+label_w/2, y+27, label_text, 12, 'green', 700, 'middle'))


def card(x, y, w, h, icon, head, body1, body2='', accent='green', fill='#ffffff'):
    p = [rect(x, y, w, h, fill), use(icon, x+16, y+14), text(x+50, y+33, head, 16, accent, 700)]
    if body1:
        p.append(text(x+18, y+60, body1, 12.5, 'muted'))
    if body2:
        p.append(text(x+18, y+79, body2, 12, 'subtle'))
    return ''.join(p)


def step_card(x, y, w, h, step, icon, head, body, accent='blue', fill='#ffffff'):
    color = {'blue':'#2a5c8a', 'green':'#126052', 'orange':'#c85a32'}[accent]
    return (rect(x, y, w, h, fill) + badge(x+20, y+20, step, color) + use(icon, x+w-43, y+14)
            + text(x+43, y+27, head, 15, accent, 700) + text(x+18, y+60, body, 12, 'muted'))


def legend(x, y):
    p = [rect(x, y, 588, 38, '#fffdf8', '#dfd8c8', 10)]
    for i, (kind, label_text) in enumerate([('sync','同步主链'),('async','异步/缓存'),('alert','降级/DLQ')]):
        sx = x + 17 + i*190
        p.extend([line(f'M {sx} {y+19} L {sx+35} {y+19}', kind), text(sx+44, y+24, label_text, 12, {'sync':'green','async':'blue','alert':'orange'}[kind], 600)])
    return ''.join(p)


def save(name, parts):
    parts.append('</svg>')
    (ROOT / 'examples' / name).write_text('\n'.join(parts) + '\n', encoding='utf-8')


# Case 05 — six-step Cache-Aside read + asynchronous order fulfillment.
title = '高并发商品查询与下单 · Cache-Aside + 异步削峰 6 步架构'
p = start(title, '客户端经网关进入订单服务，读取缓存并回源主库；写入后经 Kafka 异步履约，异常进入死信隔离。')
p += [text(52,52,title,23,'green',700),text(54,80,'ByteByteGo 步进流 × 暖纸编辑风 · 编号追踪全链路与容错边界',14,'muted'),legend(960,48)]
p += [region(48,114,320,488,'区 1 · 入口与接入层'),region(398,114,422,488,'区 2 · 核心业务域'),region(850,114,702,488,'区 3 · 存储与异步消费层')]
# Connectors are behind cards; all paths are orthogonal.
p += [line('M 208 258 L 208 398','sync'),
      line('M 342 440 L 382 440 L 382 234 L 470 234','sync'),
      line('M 580 292 L 580 390','async'),line('M 615 390 L 615 292','async'),
      line('M 750 234 L 884 234','sync'),
      line('M 750 272 L 774 272 L 774 442 L 884 442','async'),
      line('M 1142 442 L 1172 442 L 1172 223 L 1200 223','async'),
      line('M 1355 270 L 1355 396','alert')]
p += [card(74,174,268,84,'ico-client','客户端 / App','商品查询 · 提交下单','HTTPS 请求与请求 ID','blue','#e8f0f8'),
      card(74,398,268,84,'ico-gateway','API 网关','限流 / 鉴权 / 路由','统一入口治理','green','#f2f8f6'),
      card(470,190,280,102,'ico-service','商品 / 订单服务集群','无状态水平扩展 · 幂等校验','本地事务 · Outbox','green','#f2f8f6'),
      card(480,390,260,96,'ico-cache','Redis 热点缓存','TTL 随机打散 · 互斥锁','防击穿；未命中回源','blue','#e8f0f8'),
      card(884,176,258,94,'ico-db','MySQL 主库','订单表 + Outbox 表','事务内落库','green','#ffffff'),
      card(884,396,258,94,'ico-queue','Kafka 削峰队列','分区有序 · 独立消费组','异步事件解耦','blue','#e8f0f8'),
      card(1200,176,310,94,'ico-service','履约 / 通知服务','幂等消费 · 指数退避重试','消费端独立扩缩容','green','#f2f8f6'),
      card(1200,396,310,94,'ico-queue','DLQ 死信与告警','重试超限隔离兜底','人工补偿 · 自动降级','orange','#fffaf3')]
p += [badge(235,323,'1'),rect(250,311,80,24,'#faf7ef','#dfd8c8',6),text(290,328,'HTTPS 入口',11,'green',600,'middle'),
      badge(406,204,'2'),rect(384,320,76,24,'#faf7ef','#dfd8c8',6),text(422,337,'限流鉴权',11,'green',600,'middle'),
      badge(648,333,'3','#2a5c8a'),rect(663,321,76,24,'#faf7ef','#dfd8c8',6),text(701,338,'查缓存回填',10.5,'blue',600,'middle'),
      badge(816,208,'4'),rect(780,246,72,24,'#faf7ef','#dfd8c8',6),text(816,263,'回源落库',10.5,'green',600,'middle'),
      badge(814,418,'5','#2a5c8a'),rect(778,456,96,24,'#faf7ef','#dfd8c8',6),text(826,473,'异步削峰投递',10,'blue',600,'middle'),
      rect(1134,321,76,24,'#faf7ef','#dfd8c8',6),text(1172,338,'异步消费',10.5,'blue',600,'middle'),
      badge(1390,318,'6','#c85a32'),rect(1366,342,110,24,'#faf7ef','#dfd8c8',6),text(1421,359,'超限隔离告警',10,'orange',600,'middle')]
for x, head, line1, line2 in [(48,'01 · 读路径防击穿','布隆过滤 · 空值短 TTL','单飞互斥回源'),(556,'02 · 写路径最终一致','本地事务 + Outbox 落库','避免双写不一致'),(1064,'03 · 削峰与故障隔离','消费端独立扩缩容','DLQ 兜底不拖垮主链')]:
    p += [rect(x,624,486,132,'#ffffff','#dfd8c8',14),text(x+22,656,head,17,'green',700),text(x+22,691,line1,14,'muted'),text(x+22,722,line2,14,'subtle')]
p += [rect(48,776,1502,86,'#126052','#126052',14),text(76,826,'核心原则：读走缓存降延迟，写走主库保一致；慢任务进队列削峰，异常进死信可控恢复。',17,'white',600)]
save('05-system-design-step-flow.svg', p)


# Case 06 — three horizontal CI/CD/SRE lanes with a measured canary gate.
title = 'Kubernetes 微服务 CI/CD 灰度发布与自动回滚 · 泳道流水线'
p = start(title, 'CI 构建不可变制品，CD 以金丝雀与量化指标门禁交付，SRE 按结果全量放量或自动回滚。')
p += [text(52,52,title,22,'green',700),text(54,80,'三层水平泳道 × 步进编号 · 不可变镜像、金丝雀门禁与 30 秒自动止血',14,'muted'),legend(960,48)]
for y, label_text, color in [(116,'CI 持续集成','#2a5c8a'),(329,'CD 灰度交付','#126052'),(542,'SRE 放量止血','#c85a32')]:
    p += [rect(48,y,138,190,color,color,14),text(117,y+100,label_text,14,'white',700,'middle'),rect(198,y,1354,190,'#fffdf8','#cfc7b6',14,' stroke-dasharray="6,4"')]
# CI and CD rows each have three icon cards and two synchronous hand-offs.
for y, steps in [(160,[('1','ico-client','Git PR 提交','代码审查 · 分支保护'),('2','ico-service','构建与单测','Maven/Gradle 缓存 · 覆盖率门禁'),('3','ico-db','镜像扫描与签名','不可变 Digest · SBOM / 漏洞门禁')]),
                 (373,[('4','ico-db','镜像入库 & GitOps','更新声明式部署清单'),('5','ico-gateway','10% 金丝雀发布','Ingress 按权重切流 · 健康探针'),('6','ico-service','5 分钟指标门禁','对比基线 P99 / 5xx / 饱和度')])]:
    p += [line(f'M 555 {y+51} L 660 {y+51}','sync'),line(f'M 990 {y+51} L 1095 {y+51}','sync')]
    for i, (step, icon, head, body) in enumerate(steps):
        x = [225,660,1095][i]
        accent, fill = ('blue','#e8f0f8') if y == 160 else ('green','#f2f8f6')
        p.append(step_card(x,y,330,102,step,icon,head,body,accent,fill))
# CI -> CD handoff + CD -> SRE handoff + SRE decision branches.
p += [line('M 1260 262 L 1260 317 L 390 317 L 390 373','sync'),
      line('M 1260 475 L 1260 530 L 403 530 L 403 584','async'),
      line('M 578 614 L 740 614 L 740 597 L 960 597','sync'),
      line('M 578 658 L 740 658 L 740 685 L 960 685','alert'),
      card(228,584,350,104,'ico-service','门禁判定与可观测汇总','Metrics / Logs / Traces 实时比对','基线差异与错误预算','blue','#e8f0f8'),
      rect(960,560,480,74,'#f2f8f6','#b9d8d0',12),badge(984,581,'7A','#126052'),text(1010,588,'全量放量 100%',16,'green',700),text(986,619,'逐步 50% → 100% · 归档发布基线',12,'muted'),
      rect(960,648,480,74,'#fffaf3','#e6c69c',12),badge(984,669,'7B','#c85a32'),text(1010,676,'自动回滚上版',16,'orange',700),text(986,707,'指标越界 30s 切回稳定版本 · 告警值班',12,'muted'),
      rect(780,305,84,24,'#faf7ef','#dfd8c8',6),text(822,322,'制品推送',10.5,'green',600,'middle'),
      rect(780,518,84,24,'#faf7ef','#dfd8c8',6),text(822,535,'观测交接',10.5,'blue',600,'middle'),
      rect(804,585,84,24,'#faf7ef','#b9d8d0',6),text(846,602,'指标健康',10.5,'green',600,'middle'),
      rect(794,673,104,24,'#faf7ef','#e6c69c',6),text(846,690,'P99/5xx 越界',10.5,'orange',600,'middle')]
p += [rect(48,756,1504,104,'#e6f2ef','#b9d8d0',14),rect(48,756,10,104,'#126052','#126052',5),text(80,792,'发布四条红线',17,'green',700),
      text(250,790,'不可变制品（禁止手工改线上） · 灰度门禁量化放行',14,'muted',600),
      text(250,824,'异常自动回滚优先于人工排障 · 全链路变更审计留痕',14,'muted',600)]
save('06-cicd-swimlane-pipeline.svg', p)
