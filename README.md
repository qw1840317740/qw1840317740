# 樊仕駿（FAN SHIJUN）· 用 AI 智能体做业务系统的开发者

**简体中文** · [日本語](README.ja.md) · [English](README.en.md)　·　**[简历](resume/RESUME.zh.md)** · [单页作品集 PDF](portfolio/ISLANDO-zh.pdf)

现居日本埼玉 · 中文 / 日本語 / English · 专门学校国际信息学科毕业（専門士）· 目前在埼玉的公司负责 AI 应用、Web、ERP 与业务自动化（二手车和 B2B 业务）

我把业务问题做成能运行、能验证的系统。先定需求和完成标准，再让 AI 编程智能体（Codex、Claude Code）实现，用测试和真实数据核对后再上线运营。我开发并运营过电商、询价、订单后台和 AI 销售工具。个人项目方面，我做了链上市场数据的决策支持系统 MemeScope，并创办了香水包装业务 Qarura。

**AI 辅助云部署与运维**　我在 Google Cloud 和 AWS 上用 AI 辅助配置服务器、部署网站和排查故障，管理 DNS、HTTPS 和 CDN，并接入云端 AI 服务处理内容。

## 工作方式

1. **先写需求和完成标准**　开工前先定好做到什么算完成、用哪些数字作证据。
2. **智能体写代码，我做判断**　智能体写的代码要经过测试、真实数据和日志核对才采用。确认不了的事项记为「待确认」。
3. **留下决策记录**　MemeScope 的方针变更都追加到决策记录里，换一个智能体或换一台电脑也能接着做。[Whiplash](https://github.com/qw1840317740/whiplash) 就是为这种工作方式做的完成验收工具。

## MemeScope · 链上市场数据的决策支持系统（个人项目 · 代码未公开）

`Python 3.12 · Node.js · SQLite · systemd · nginx · Solana · Jupiter API`

系统跟踪 Solana 上的钱包买卖，用模拟账户检验跟单策略。**不签名、不广播真实交易。** 设计和方针由我负责，大部分代码由 AI 编程智能体编写。

- **运营**　Python 服务和 Node.js 交易解析服务在 VPS 上由 systemd 和 nginx 运行，定时报告和通知也由服务器端定时任务执行。
- **不猜价格**　交易解析采用开源的 solana-dex-parser，先与原有解析器并行比较。解析不了的交易不猜价格，记为未解析。
- **外部 API 管控**　把卖出报价请求统一进一个队列，按优先级调度，速率控制在官方上限的 80%。
- **先验证再切换**　策略变更要经过样本外数据验证和与现有方案的对比，再由人工批准后才切换。
- **测试**　截至 2026 年 11 月 5 日，VPS 上全部 944 项测试通过。

## [Qarura](https://qarurapack.com/) · 面向海湾国家的香水包装业务（个人事业）

`Three.js · WebGL · GitHub Actions · Firebase Hosting · 英语 / 阿拉伯语`

为阿联酋、沙特等海湾国家的小型香水品牌定制瓶子和礼盒，100 套起订。从网站制作到获客由我一人推进。

- **3D 工作室**　品牌上传 Logo 后，可以在瓶子和礼盒上拖动调整并预览。询价草稿直接读取所选配置，不依赖 3D 渲染。
- **自动部署**　GitHub Actions 预渲染页面，用不存放密钥的认证方式（Workload Identity Federation）发布到 Firebase Hosting。按文件哈希确定上传内容，避免漏传和错传。
- **获客**　与 AI 智能体一起整理了 535 个品牌的潜在客户名单，正在做邮件开发。

> **浏览器验证**　在 Chromium 中分别开启和关闭 WebGL，切换款式、修改数量后，两种情况下询价草稿都随之更新。

> **部署实测**　截至 2026 年 12 月 14 日，主分支最近 20 次推送触发的部署中 19 次成功。成功任务从开始到结束的耗时中位数为 93 秒，不含排队时间。

## 跨境电商 · 在营项目

`Vue 3 · Java · MySQL · Redis · Docker · AWS Lightsail`

我开发并运营多语言商城，负责支付接入、订单核对与 AWS 部署。买家从收银台返回时，系统先确认是否已经付款。若一直未确认，买家可以携带订单号联系客服，消息由本人发送。

**[查看系统架构、支付排查与四项前端测试](portfolio/commerce/README.md)** · [日文案例 PDF](portfolio/commerce/ec-case-ja.pdf)

[![订单付款占比由 28.0% 升至 43.4%，右侧为脱敏订单截图](portfolio/commerce/overview-zh.png)](portfolio/commerce/README.md)

## [Minato](https://github.com/qw1840317740/minato) · 日本中小企业的海外客户开发工作台

`Rust · Axum · SQLite · WebAssembly`

用有田烧和八女抹茶两个案例，演示从候选企业排序、原文核对到英文提案审批和销售交接的全过程。Axum 服务端与离线版共享 Rust 业务逻辑。试着给提案加上一句未经确认的交期，观察审批如何被拦截。

**[离线演示 ZIP](https://github.com/qw1840317740/minato/raw/refs/heads/main/docs/Minato-demo.zip)** · [源码](https://github.com/qw1840317740/minato) · [销售交接单 PDF](https://github.com/qw1840317740/minato/blob/main/docs/handoff.pdf) · [18 项 Rust 测试](https://github.com/qw1840317740/minato/blob/main/tests/flow.rs)

[![Minato · 日本中小企业的海外客户开发工作台](https://raw.githubusercontent.com/qw1840317740/minato/main/docs/home.png)](https://github.com/qw1840317740/minato)

## 网站与业务系统

_项目已匿名化。功能测试在本地使用模拟数据和服务。_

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
