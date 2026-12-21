# ISLANDO · 全栈 Web 开发与 AI 产品

**简体中文** · [日本語](README.ja.md) · [English](README.en.md)　·　**[单页作品集 PDF](portfolio/ISLANDO-zh.pdf)**

我负责电商、3D 定制和多语言询价网站从需求设计、前后端开发到上线维护的全过程，也为业务团队开发订单后台和 AI 销售工具。

**AI 辅助云部署与运维**　我在 Google Cloud 和 AWS 上用 AI 辅助配置服务器、部署网站和排查故障，管理 DNS、HTTPS 和 CDN，并接入云端 AI 服务处理内容。

## 跨境电商 · 从三语商城到采购履约

`Vue 3 · Java 17 · MySQL · Redis · Docker · AWS Lightsail`

我独立负责这家在营网店的前端开发、Java 后端扩展和 AWS 运维。买家用简中、繁中或英文选购，结算后可以查物流、联系客服和申请售后。运营端将不同订单的同款商品合并采购，再按订单逐件核对打包。

**[查看商城、采购后台、业务流程与技术验证](portfolio/commerce/README.md)** · [日文案例 PDF](portfolio/commerce/ec-case-ja.pdf)

[![虚构商品与测试订单展示的商城首页、采购汇总、结算和客服界面](portfolio/commerce/overview-zh.png)](portfolio/commerce/README.md)

### [Engineering Lab · 同一笔付款同时确认 24 次，会入账几次？](engineering-lab/README.zh.md)

在独立的 Java / MySQL 实验中，两个 JVM 用 24 个连接同时确认一笔虚构付款，最终只写入 1 条流水和 1 条待发送事件。另有进程中断重试、备份恢复和索引对照测试。所有数据均为本地生成。

[查看 GitHub Actions 复跑记录](https://github.com/qw1840317740/qw1840317740/actions/runs/49436207620) · [本地实测报告](engineering-lab/reports/preview.png)

## [Minato](https://github.com/qw1840317740/minato) · 日本中小企业的海外客户开发工作台

`Rust · Axum · SQLite · WebAssembly`

用有田烧和八女抹茶两个案例，演示从候选企业排序、原文核对到英文提案审批和销售交接的全过程。Axum 服务端与离线版共享 Rust 业务逻辑。试着给提案加上一句未经确认的交期，观察审批如何被拦截。

**[在线体验（免登录）](https://minato-porcelain.grittyhero4096.chatgpt.site)** · [离线演示 ZIP](https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip) · [源码](https://github.com/qw1840317740/minato) · [销售交接单 PDF](https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf) · [18 项 Rust 测试](https://github.com/qw1840317740/minato/blob/main/tests/flow.rs)

[![Minato · 日本中小企业的海外客户开发工作台](https://raw.githubusercontent.com/qw1840317740/minato/main/docs/home.png)](https://minato-porcelain.grittyhero4096.chatgpt.site)

## 网站与业务系统

_项目已匿名化。功能测试在本地使用模拟数据和服务，部署耗时来自 GitHub Actions 的实际执行记录。_

### 3D 产品定制与询价

`Three.js · WebGL · GitHub Actions · Firebase Hosting`

客户可切换材质、上传并拖动 Logo。询价草稿直接读取所选配置，不依赖 3D 渲染。

我用 GitHub Actions 自动预渲染页面并发布到 Firebase Hosting。脚本按文件哈希确定需要上传的内容，省去人工逐项比对和选文件的时间，降低漏传和错传风险。

> **浏览器验证**　在 Chromium 中分别开启和关闭 WebGL，切换款式、修改数量后，两种情况下询价草稿都随之更新。

> **部署实测**　截至 2026 年 12 月 14 日，该站最近 20 次主分支推送触发的部署中，19 次成功。成功任务从开始到结束的耗时中位数为 93 秒，不含排队时间。

### 电商网站与订单后台

`Next.js · TypeScript · React`

我开发了商品搜索、收藏、结算和订单管理。为处理购物车中的过期价格，下单接口会重新查询商品目录，再按数量、运费、税费和优惠券计算总额。

> **订单接口 · 6 项通过**　购物车单价为 900，目录现价为 1,200，买两件时商品小计为 2,400。空购物车、商品不存在、未登录或账号未验证时，均未写入订单。

### B2B 批发平台

`JavaScript · Node.js · PostgreSQL`

采购人员可以按品牌浏览商品、收藏备选品并批量询价。客户回执与通知邮件共用询价编号，方便业务人员核对需求。

> **询价接口 · 3 项通过**　正常提交时回执和邮件编号一致。邮件服务拒收时，接口发出事务回滚指令，向用户返回失败。邮箱格式无效时，不调用数据库和邮件服务。

### 多语言汽车服务网站

`Next.js · next-intl · Prisma · Zod`

我用 next-intl 构建多语言页面，用 Zod 校验购车需求，通过 Prisma 保存询盘，再由系统发出邮件通知。业务人员可在后台查看报价与确认状态。

### AI 销售工作台

`Next.js · TypeScript · PostgreSQL · LLM API`

我将潜在客户检索、网站资料整理、匹配度评分和邮件起草整合到一个工作台。销售人员可以给出改写要求，审核后自行决定是否发送。

## 可公开验证的工程实践

| [Branch Map](https://github.com/qw1840317740/branch-map) · 实时预览 | [Whiplash](https://github.com/qw1840317740/whiplash) · 本地测试报告 |
| :--- | :--- |
| ![报价方案演示，使用示例数据](portfolio/branch-map.png) | ![43 项测试通过，另附模拟停止事件的处理结果](portfolio/whiplash.png) |
| 报价方案演示，使用示例数据 · [查看源码与复现步骤](verification/) | 43 项测试通过，另附模拟停止事件的处理结果 · [复现测试](verification/whiplash.md) |

### [Branch Map](https://github.com/qw1840317740/branch-map)

我用 Python 和 JavaScript 为讨论路线图实现了实时预览。浏览器携带版本标识请求更新，内容未变时服务端返回 304。修改节点会生成新快照，错误连线不会覆盖上一次成功的预览。

[复现 3 项测试](https://github.com/qw1840317740/qw1840317740/tree/main/verification) · [浏览器端](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/preview.html#L52-L70) · [渲染与 HTTP 服务](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L74-L138) · [使用示例](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-workflow.md)

### [Whiplash](https://github.com/qw1840317740/whiplash)

我为 Claude Code 和 Codex 开发了任务验收工具。为避免打断无关会话，我调整了任务归属判断，并用回归测试验证仅显示工具说明不会触发拦截。

[会话逻辑](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [回归测试](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [持续集成](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml)
