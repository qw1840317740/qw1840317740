# ISLANDO · 全栈 Web 开发与 AI 产品

**简体中文** · [日本語](README.ja.md) · [English](README.en.md)　·　**[单页作品集 PDF](portfolio/ISLANDO-zh.pdf)**

我开发电商网站、3D 产品定制器和多语言询价平台，也为业务团队搭建订单后台和 AI 销售工具。我负责需求梳理、界面设计、前后端开发、部署和维护，多个网站已上线运营。

| [Branch Map](https://github.com/qw1840317740/branch-map) · 实时预览 | [Whiplash](https://github.com/qw1840317740/whiplash) · 本地测试报告 |
| :--- | :--- |
| ![报价方案演示，使用示例数据](portfolio/branch-map.png) | ![43 项测试通过，另附模拟停止事件的处理结果](portfolio/whiplash.png) |
| 报价方案演示，使用示例数据 · [查看源码与复现步骤](verification/) | 43 项测试通过，另附模拟停止事件的处理结果 · [复现测试](verification/whiplash.md) |

## 网站与业务系统

_以下案例已匿名处理。验证在本地使用虚构数据进行，数据库读写、邮件发送和订单保存均为模拟操作。_

### 电商网站与订单后台

`Next.js · TypeScript · React`

我开发了商品搜索、收藏、结算和订单管理。为处理购物车中的过期价格，下单接口会重新查询商品目录，再按数量、运费、税费和优惠券计算总额。

> **订单接口 · 6 项通过**　购物车单价为 900，目录现价为 1,200，买两件时商品小计为 2,400。空购物车、商品不存在、未登录或账号未验证时，均未写入订单。

### 3D 产品定制与询价

`Three.js · WebGL · GitHub Actions · Firebase Hosting`

客户可以切换包装材质、上传 Logo 并在模型上拖动定位。我将选项与渲染分开，让询价草稿直接读取配置，并用 GitHub Actions 自动部署网站。

> **浏览器验证**　在 Chromium 中分别开启和关闭 WebGL，切换款式、修改数量后，两种情况下询价草稿都随之更新。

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

### [Branch Map](https://github.com/qw1840317740/branch-map)

我用 Python 和 JavaScript 为讨论路线图实现了实时预览。浏览器携带版本标识请求更新，内容未变时服务端返回 304。修改节点会生成新快照，错误连线不会覆盖上一次成功的预览。

[复现 3 项测试](https://github.com/qw1840317740/qw1840317740/tree/main/verification) · [浏览器端](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/preview.html#L52-L70) · [渲染与 HTTP 服务](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L74-L138) · [使用示例](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-workflow.md)

### [Whiplash](https://github.com/qw1840317740/whiplash)

我为 Claude Code 和 Codex 开发了任务验收工具。为避免打断无关会话，我调整了任务归属判断，并用回归测试验证仅显示工具说明不会触发拦截。

[会话逻辑](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [回归测试](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [持续集成](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml)
