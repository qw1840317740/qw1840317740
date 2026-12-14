# 简历

**樊仕駿（FAN SHIJUN）**　现居日本埼玉 · GitHub [qw1840317740](https://github.com/qw1840317740)

**简体中文** · [日本語](RESUME.ja.md) · [English](RESUME.en.md) · [Word 版](RESUME.zh.docx) · [GitHub 主页](../README.md)

## 概述

我用 AI 编程智能体（Codex、Claude Code）把业务问题做成能运行的系统：先定需求和完成标准，让智能体实现，再用测试和真实数据核对后上线。目前在埼玉的公司负责 AI 应用、Web 开发、ERP 和业务自动化。个人方面，我设计并运营链上市场数据的决策支持系统 MemeScope，并创办了面向海湾国家的香水包装业务 Qarura。

## 工作经历

**埼玉的公司（名称不公开）**　在职

- 负责 AI 应用、Web 开发、ERP 和业务自动化，支持二手车和 B2B 业务。
- 在 Google Cloud 和 AWS 上用 AI 辅助配置服务器、部署和排查故障，管理 DNS、HTTPS 和 CDN。

## 主要项目

**MemeScope**　链上市场数据的决策支持系统（个人项目）

- 跟踪 Solana 上的钱包买卖，用模拟账户检验跟单策略。不签名、不广播真实交易。
- 我负责设计和方针，大部分代码由 AI 编程智能体编写。用决策记录和交接文档，让其他智能体或其他电脑可以接着做。
- Python 3.12 服务和 Node.js 交易解析服务在 VPS 上由 systemd 和 nginx 运行。卖出报价 API 请求统一进一个按优先级调度的队列，速率控制在官方上限的 80%。
- 解析不了的交易记为未解析，不猜价格。策略变更须经样本外验证、与现有方案对比和人工批准。截至 2026 年 11 月 5 日，VPS 上全部 944 项测试通过。

**Qarura**　面向海湾国家的香水包装业务（个人事业，[qarurapack.com](https://qarurapack.com/)）

- 为小型香水品牌定制瓶子和礼盒，100 套起订。搭建了英语和阿拉伯语网站。
- Three.js 3D 工作室让品牌把 Logo 放到瓶子和礼盒上预览，并直接进入询价。
- GitHub Actions 用不存放密钥的认证方式自动部署到 Firebase Hosting。截至 2026 年 12 月 14 日，最近 20 次部署 19 次成功，耗时中位数 93 秒。
- 与 AI 智能体一起整理了 535 个品牌的潜在客户名单，正在做邮件开发。

**跨境电商网店**（在营）　Vue 3 · Java · MySQL · Redis · Docker · AWS Lightsail

- 负责多语言商城的支付接入、订单核对和 AWS 部署。买家从收银台返回时向支付机构查单，仍未确认时可带订单号联系客服。
- 订单付款占比由 28.0% 升至 43.4%。[案例](../portfolio/commerce/README.md)

**Minato**　日本中小企业的海外客户开发工作台（公开，Rust · Axum · SQLite · WebAssembly）

- 覆盖候选企业排序、英文提案审批和销售交接。服务端与离线版共享 Rust 业务逻辑，18 项测试。[源码](https://github.com/qw1840317740/minato)

**其他开发**

- 电商网站与订单后台（Next.js · TypeScript）、B2B 批发平台（Node.js · PostgreSQL）、多语言汽车服务网站（Next.js · next-intl · Prisma）、AI 销售工作台（Next.js · LLM API）。
- 公开工具：[Whiplash](https://github.com/qw1840317740/whiplash)（Claude Code 和 Codex 的任务验收工具，43 项测试，CI）、[Branch Map](https://github.com/qw1840317740/branch-map)（讨论路线图的实时预览）。

## 技能

- **AI 开发**　Codex、Claude Code、智能体技能与钩子开发、LLM API 业务集成
- **编程语言**　TypeScript、JavaScript、Python、Java、Rust
- **框架**　Vue 3、React、Next.js、Node.js、Axum、Three.js
- **数据**　MySQL、PostgreSQL、SQLite、Redis、Prisma
- **基础设施**　AWS（Lightsail）、Google Cloud、Firebase Hosting、Docker、GitHub Actions、systemd、nginx

## 学历

专门学校 国际信息学科毕业（専門士）

## 语言

中文、日语、英语
