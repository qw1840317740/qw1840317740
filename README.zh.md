![ISLANDO · 全栈 Web 工程与可控 AI 产品开发](portfolio/hero-zh.png)

<p align="center">
  <a href="README.md">English</a> · <a href="README.ja.md">日本語</a> · <strong>简体中文</strong>
  &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="portfolio/ISLANDO-zh.pdf"><strong>单页作品集 PDF</strong></a> ·
  <a href="portfolio/commerce/ec-case-zh.pdf"><strong>跨境电商深度案例 PDF（3页）</strong></a> ·
  <a href="https://minato-porcelain.grittyhero4096.chatgpt.site"><strong>Rust + WASM 免登录在线体验</strong></a>
</p>

<!-- Contact Bar: 运行 `PORTFOLIO_EMAIL=you@domain.com python3 tools/build_all.py` 可一键在三语主页与 PDF 中注入直联邮箱或主页。 -->
> **协作方式与工作语言** — 全栈与 AI 产品工程师，支持 **英语、日语、中文** 三语工作流（`UTC+9`，适应跨时区异步远程协作，可覆盖美西、欧洲与亚太核心时段）。技术交流与岗位合作请通过 [GitHub (@qw1840317740)](https://github.com/qw1840317740) 联系。

---

## 01 · 在营生产系统与高并发事务验证

### 在营跨境电商 · 从三语商城到合并采购履约
`Vue 3 · Java 17 (Yudao / Spring) · MySQL · Redis · Docker · Caddy · AWS Lightsail`

我作为唯一工程师独立负责这家在营跨境网店的前端架构、Java 17 后端扩展与 AWS 生产运维。买家使用**简中、繁中、英文**选购结算、按计费重量试算国际运费、追踪物流并按商品提交售后凭证；运营后台则通过双视图状态模型，**在采购时跨订单合并同款需求（排除暂缓单），在打包时按订单逐件核对明细与对账**。

**[阅读完整系统架构与业务闭环案例](portfolio/commerce/README.md)** · **[中文深度案例 PDF（3页）](portfolio/commerce/ec-case-zh.pdf)** · [English PDF](portfolio/commerce/ec-case-en.pdf) · [日本語 PDF](portfolio/commerce/ec-case-ja.pdf)

[![虚构商品与测试订单展示的三语商城首页、合并采购后台、结算校验与客服界面](portfolio/commerce/overview-zh.png)](portfolio/commerce/README.md)

* **生产运营增长实绩**（截至 2026 年 12 月 14 日中午 JST 的生产库周汇总）：对比 11 月 16–29 日与 11 月 30–12 月 13 日两个连续 14 天周期，订单量增长 **+112%**，新注册用户增长 **+65.5%**，订单付款占比由 **28.0% 升至 43.4%**（+15.4 个百分点；分母含未尝试支付订单及付款后退款订单，严格作为同期群业务走势报告，不做单点改动的强行归因）。
* **前端状态与并发韧性**：为报价请求分配单调递增序号，杜绝弱网下旧运费/优惠券响应晚到覆盖新总价；采购勾选乐观更新失败时自动回滚至服务端真实进度。

### [Engineering Lab · 两个 JVM 用 24 个连接同时确认同一笔付款，会入账几次？](engineering-lab/README.zh.md)
`Java 21 · MySQL 8 · JDBC 事务 · Python 离线审计套件 · GitHub Actions CI`

为了在不公开商业源码和客户数据的前提下让技术评审官独立核验核心交易可靠性，我编写了这套零外部黑盒的 Java + MySQL 故障注入与压测实验室，并在 GitHub Actions 上实现异机自动复跑。

[![独立实验报告：双进程 24 连接并发确认付款与 5 万商品索引前后对照](engineering-lab/reports/preview.png)](engineering-lab/README.zh.md)

| 核心工程追问 | 架构取舍与可复跑验证结果 |
| :--- | :--- |
| **为什么不能只靠 JVM 内存锁？** | 支付异步回调与前端主动查单可能同时落到不同实例。[`Payment.java`](engineering-lab/src/Payment.java) 先对订单行加排他锁（`FOR UPDATE`），再结合流水号与订单号双重唯一约束（[`schema.sql`](engineering-lab/src/schema.sql)），在同一事务内原子写入账本流水、订单状态与待发送事件——双 JVM 24 连接并发争抢下稳定产出 **1 条流水、1 条事件、23 次幂等重放**。 |
| **写完流水、提交前进程崩溃怎么办？** | 故障钩子在插入流水后立即强杀 JVM；外部连接核验已提交流水与事件均为 **0**，重试后收敛为 **1**。金额/币种不符、取消后晚到账款或单号跨单复用均保持原状态并转入 `review` 待复核表。 |
| **P95 延迟下降 `-59.2%` 会不会只是缓存预热？** | 从 5 万件商品按分类取最新 20 条，添加 `(category, id)` 覆盖索引后 P95 由 **70.732 ms 降至 28.875 ms**；在**同一个已预热的 Java + MySQL 进程**上删掉索引复测，P95 立即回升至 **65.236 ms**，经 **7,720 次有效 HTTP 读取**排除了预热假象。 |

**[查看实验源码与复跑步骤](engineering-lab/README.zh.md)** · **[架构边界与 AI 协作审计记录](engineering-lab/docs/engineering.md)** · **[GitHub Actions 异机复跑记录](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620)** · **[审计器篡改拒绝单测](engineering-lab/tools/test_audit.py)**

---

## 02 · 交互式开源代表作 — [Minato](https://github.com/qw1840317740/minato)（海外客户开发工作台）
`Rust · Axum · SQLite · WebAssembly · HTML5 Canvas 球面投影`

面向日本中小企业出海获客的线索评估与英文提案治理工作台（以**有田烧**与**八女抹茶**为双商材案例）。多会话 **Axum + SQLite 服务端**与**免安装纯浏览器离线版**共享同一套 Rust 核心业务 Crate。

**[免登录在线体验](https://minato-porcelain.grittyhero4096.chatgpt.site)** · **[GitHub 源码](https://github.com/qw1840317740/minato)** · **[离线单文件演示包 (ZIP)](https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip)** · **[销售交接单 PDF 样例](https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf)** · **[18 项 Rust 集成测试](https://github.com/qw1840317740/minato/blob/main/tests/flow.rs)**

[![Minato · 有田烧彩绘瓷盘球面航路图与折纸鹤动画工作台](https://raw.githubusercontent.com/qw1840317740/minato/main/docs/home.png)](https://minato-porcelain.grittyhero4096.chatgpt.site)

* **置于生成式文本之上的确定性合规护栏**：无论使用证据模板还是可选 OpenAI `gpt-4.1-mini` 起草邮件，Rust 审批引擎都会执行确定性合规拦截——试着在草稿中加入一句未经证实的 `We ship within three days.`，系统会立即识别无依据交期承诺并阻断审批；对原文声明拒绝推销的企业（如匹配度高达 82 分的 *Halcyon Goods*）则直接锁死草拟入口。
* **跨标签页与双运行时的乐观并发保护**：服务端通过 `HttpOnly` 会话隔离与 SQLite 版本号校验（过期写入返回 `HTTP 409`），离线 WASM 版结合 `Web Locks API` 串行化写入，防止另一标签页已将客户转为暂缓时打印出过期交接单。
* **球面大圆航路与 ECB 汇率引擎**：在彩绘瓷盘 Canvas 上实时投影 Natural Earth 海岸线与大圆航路、渲染沿折痕扇翼的 3D 折纸鹤动画（尊重系统减少动态效果设置），并基于 Frankfurter v2 接入欧洲央行参考汇率精确换算。

---

## 03 · 3D Web 交互定制与交易型业务系统

_商业交付项目已做脱敏处理。核心状态与接口契约通过本地模拟服务验证，部署成功率与耗时取自 GitHub Actions 生产流水线日志。_

![3D 产品定制器状态解耦架构与 Next.js / TypeScript / Node.js / PostgreSQL 业务契约验证面板](portfolio/systems-zh.png)

* **渲染无关的 3D 定制架构（`Three.js · WebGL · Firebase Hosting`）**：将款式、材质、Logo 拖拽坐标与数量存储在独立于 WebGL 渲染循环的规范化状态源中——在 Chromium **开启与强制禁用 WebGL** 两种模式下询价草稿均精准同步；配合文件哈希增量预渲染发布流水线，实现 **主分支近 20 次推送 19 次成功、中位耗时 93 秒**。
* **防御式服务端契约（`Next.js · TypeScript · Node.js · PostgreSQL · Prisma · Zod`）**：覆盖防止购物车旧单价篡改的服务端实时重核价（**6/6 检查通过**）、回执与通知共享单号且邮件拒收自动回滚事务的 B2B 批量询价（**3/3 检查通过**）、Zod + Prisma 多语言汽车询盘系统，以及锁定人工最终发送权的 AI 销售工作台。

---

## 04 · 开源 AI Agent 基础设施与工程准则

![Branch Map HTTP 304 实时推演预览与 Whiplash 43 项测试验收引擎](portfolio/ai-tooling-zh.png)

| 开源工具仓库 | 核心机制与可复查源码证据 |
| :--- | :--- |
| **[Branch Map](https://github.com/qw1840317740/branch-map)**<br>`Python · JavaScript · Graphviz` | **面向 Codex 的多路线状态推演画布**：在头脑风暴中维护并行路线、新证据约束与跨分支合流条件。浏览器端携带 `ETag` 轮询，未变更返回 `HTTP 304`；非法连线被拒绝时完好保留上一版有效 PNG 快照。<br>[复现 3 项集成测试](verification/README.md) · [浏览器轮询实现](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/preview.html#L52-L70) · [快照渲染与 HTTP 服务](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L74-L138) · [报价推演示例](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-workflow.md) |
| **[Whiplash](https://github.com/qw1840317740/whiplash)**<br>`Python · 零外部依赖 · CI` | **面向 Claude Code 与 Codex 的确定性完成度门禁**：接管“现在该不该停”的判定——仅当 `.whiplash/PLAN.md` 清单完成且验证命令通过才允许结束回合，并通过会话归属回归测试确保仅展示工具说明不会误拦无关会话。<br>[复现 43 项测试](verification/whiplash.md) · [会话归属判定](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [回归测试](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [GitHub Actions CI](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml) |

### 我如何在生产工程中驾驭 AI
1. **用确定性契约包裹概率模型**：资金入账、目录重核价、外发合规拦截与 Agent 停止判定全部由数据库约束、强类型 Schema 与状态机兜底，绝不依赖提示词的“自觉遵守”。
2. **用可执行验证替代口头承诺**：跨 JVM 支付竞争、弱网乱序响应、WebGL 禁用降级与钩子误触发等关键故障模式，均沉淀为可独立复跑的测试套件或 CI 流水线。
