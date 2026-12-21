![ISLANDO · 全栈 Web 系统与业务工具开发](portfolio/hero-zh.png)

[English](README.md) · [日本語](README.ja.md) · **简体中文**　|　**[单页作品集 PDF](portfolio/ISLANDO-zh.pdf)** · **[跨境电商案例 PDF（3 页）](portfolio/commerce/ec-case-zh.pdf)** · **[Minato 在线演示](https://minato-porcelain.grittyhero4096.chatgpt.site)**

我负责在线商城、3D 产品定制、多语言询价网站与业务后台从需求梳理、前后端开发到上线维护的全过程；在 AWS 和 Google Cloud 上独立完成服务器部署、Docker 容器运维以及 DNS、HTTPS 与 CDN 配置。工作语言：英语、日语、中文（`UTC+9`）。

## 跨境电商 · 从三语商城到采购履约

`Vue 3 · Java 17 · MySQL · Redis · Docker · Caddy · AWS Lightsail`

我独立负责这家在营跨境网店的前端开发、基于 Yudao 的 Java 后端扩展与 AWS 运维。买家可用简中、繁中或英文选购商品、按计费重量试算国际运费、追踪物流并按商品提交售后申请；运营后台则将多笔待发订单的同款商品合并采购，再在打包时切换回单笔订单明细逐件核对。

**[查看商城、采购后台与系统架构](portfolio/commerce/README.md)** · **[中文案例 PDF（3 页）](portfolio/commerce/ec-case-zh.pdf)** · [English PDF](portfolio/commerce/ec-case-en.pdf) · [日本語 PDF](portfolio/commerce/ec-case-ja.pdf)

[![虚构商品与测试订单展示的商城首页、采购汇总、结算和客服界面](portfolio/commerce/overview-zh.png)](portfolio/commerce/README.md)

对比 2026 年 11 月 16–29 日与 11 月 30 日–12 月 13 日两个连续两周周期（截至 12 月 14 日中午 JST 的生产库周汇总），订单量增长 **112%**，新注册人数增长 **65.5%**，订单付款占比由 **28.0% 升至 43.4%**（分母含未尝试支付订单及付款后退款订单，仅作同期群数据汇总，不归因于单次提示修改）。

### [Engineering Lab · 同一笔付款同时确认 24 次，会入账几次？](engineering-lab/README.zh.md)

`Java 21 · MySQL 8 · JDBC · Python · GitHub Actions`

由于线上商城的支付源码与订单记录不对外公开，我用合成数据独立编写了这套 Java 与 MySQL 实验，便于在本地或 CI 中直接复跑核对并发入账、故障恢复和索引效果。

[![两个进程并发确认付款及 5 万件商品查询索引前后对照](engineering-lab/reports/preview.png)](engineering-lab/README.zh.md)

| 验证问题 | 实现方式与复跑结果 |
| :--- | :--- |
| 为什么不用 JVM 进程内锁？ | 支付异步回调与前端查单可能落到不同实例。[`Payment.java`](engineering-lab/src/Payment.java) 先锁定订单行（`FOR UPDATE`），配合 [`schema.sql`](engineering-lab/src/schema.sql) 中流水号与订单号的唯一约束，在同一事务内写入流水、订单状态与待发送事件。两个 JVM 用 24 个连接同时确认同一笔付款时，仅写入 **1 条流水和 1 条待发送事件**，其余 23 次识别为重复。 |
| 提交前进程退出会怎样？ | 在插入流水后、提交事务前强制终止 JVM，外部连接看到的流水和事件均为 **0**，重试后各写入 1 条。金额或币种不符、取消后到账等异常保持原订单状态并记入待复核表。 |
| P95 下降 `-59.2%` 是预热造成的吗？ | 从 5 万件商品按分类取最新 20 条，加上 `(category, id)` 覆盖索引后 P95 由 **70.732 ms 降至 28.875 ms**；在同一个运行中的 Java 与 MySQL 实例上删掉索引复测，P95 回到 **65.236 ms**，7,720 次计时请求返回均符合预期。 |

[源码与复跑步骤](engineering-lab/README.zh.md) · [设计取舍与测试边界](engineering-lab/docs/engineering.md) · [GitHub Actions 复跑记录](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620) · [校验器反向测试](engineering-lab/tools/test_audit.py)

## [Minato](https://github.com/qw1840317740/minato) · 日本中小企业的海外客户开发工作台

`Rust · Axum · SQLite · WebAssembly · Canvas`

以有田烧和八女抹茶两类出口商品为例，支持筛选海外候选买家、核对匹配原文、审批英文开发信并导出销售交接单 PDF 与 CSV。Axum + SQLite 服务端与免安装浏览器离线版共享同一套 Rust 核心代码。

**[在线体验（免登录）](https://minato-porcelain.grittyhero4096.chatgpt.site)** · [离线演示 ZIP](https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip) · [源码](https://github.com/qw1840317740/minato) · [销售交接单 PDF](https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf) · [18 项 Rust 测试](https://github.com/qw1840317740/minato/blob/main/tests/flow.rs)

[![Minato · 日本中小企业的海外客户开发工作台](https://raw.githubusercontent.com/qw1840317740/minato/main/docs/home.png)](https://minato-porcelain.grittyhero4096.chatgpt.site)

试着在提案草稿中加入一句未经确认的交期 `We ship within three days.`，审批检查会识别并拦截通过；对网页中声明拒绝推销的企业（例如匹配度 82 分的 *Halcyon Goods*），系统会自动禁用起草按钮。服务端 SQLite 版本号校验（`HTTP 409`）与离线版 `Web Locks API` 可防止另一标签页已将客户转为暂缓时打印出旧交接单。

## 网站与业务系统

_以下客户项目已做匿名处理。功能测试在本地使用模拟数据与接口完成，部署耗时来自 GitHub Actions 的实际运行记录。_

### 3D 产品定制与询价发布

`Three.js · WebGL · GitHub Actions · Firebase Hosting`

![3D 渲染与配置状态分离及文件哈希增量发布流程](portfolio/systems-zh.png)

客户可切换材质、上传并拖动 Logo，询价草稿直接读取独立保存的配置数据，不依赖 3D 渲染。在 Chromium 中分别开启和关闭 WebGL 测试，切换款式与修改数量后询价草稿均正常同步。GitHub Actions 自动执行页面预渲染并按文件哈希筛选上传至 Firebase Hosting：截至 2026 年 12 月 14 日，主分支最近 20 次推送触发的部署中有 **19 次成功**，成功任务中位耗时 **93 秒**（不含排队时间）。

### 电商与业务管理后台

| 项目 | 技术栈 | 实现重点与本地验证 |
| :--- | :--- | :--- |
| **电商网站与订单后台** | `Next.js · TypeScript · React` | 实现商品搜索、收藏、结算与订单管理。为避免购物车残留旧价格，下单接口在服务端重新查询目录现价并结合运费、税费和优惠券计算总额（购物车单价 900、现价 1,200 买两件时小计为 2,400；空车、商品不存在或账号未验证均未落库，**6 项接口检查通过**）。 |
| **B2B 批发询价平台** | `Node.js · JavaScript · PostgreSQL` | 按品牌浏览目录、收藏备选品并批量提交询价，客户回执页与业务通知邮件共用同一询价单号。**3 项接口检查通过**：邮件服务拒收时回滚数据库事务，邮箱格式无效时不调用数据库与邮件服务。 |
| **多语言汽车服务网站** | `Next.js · next-intl · Prisma · Zod` | 用 `next-intl` 构建多语言页面，`Zod` 校验购车需求后通过 `Prisma` 保存询盘并触发邮件通知，业务人员可在后台跟进报价与确认状态。 |
| **销售线索整理与草拟后台** | `Next.js · TypeScript · PostgreSQL · LLM API` | 将潜客检索、站点资料整理、匹配度评分与邮件起草合并到同一工作台，支持按要求改写草稿，由销售人员审核后决定是否发送。 |

## 开源开发工具

| [Branch Map](https://github.com/qw1840317740/branch-map) · 实时预览 | [Whiplash](https://github.com/qw1840317740/whiplash) · 本地测试报告 |
| :--- | :--- |
| ![报价方案演示，使用示例数据](portfolio/branch-map.png) | ![43 项测试通过，另附模拟停止事件的处理结果](portfolio/whiplash.png) |
| 报价方案演示，使用示例数据 · [查看复现步骤](verification/README.md) | 43 项测试通过与模拟拦截结果 · [复现测试](verification/whiplash.md) |

* **[Branch Map](https://github.com/qw1840317740/branch-map)** (`Python · JavaScript · Graphviz`)：用 Python 和 JavaScript 为讨论路线图提供实时预览。浏览器携带版本标识轮询，内容未变时返回 `HTTP 304`；修改节点生成新快照，错误连线不会覆盖上一版正常预览。[复现 3 项测试](verification/README.md) · [浏览器端](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/preview.html#L52-L70) · [渲染与 HTTP 服务](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L74-L138)
* **[Whiplash](https://github.com/qw1840317740/whiplash)** (`Python · 零外部依赖 · GitHub Actions`)：为 Claude Code 和 Codex 编写的任务完成度检查工具，在计划清单与验证命令通过前阻止中途停下。为避免打断无关会话，用回归测试区分工具说明的被动展示与真实调用。[会话逻辑](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [回归测试](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [持续集成](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml)
