# ISLANDO

全栈工程师。我开发并运营业务系统：网店、订单与采购工具、公司内部的自动化，从数据库一直做到上线运维。

[English](README.md) · [日本語](README.ja.md) · **简体中文**

<br>

### 跨境电商网店

[![在营网店首页（测试账号展示）](profile/store.png)](portfolio/commerce/README.md)

一家支持三种语言的在营网店，包括结算、按重量计算的国际运费、按商品申请售后，以及把未发货订单合并采购的后台。从 Vue 3 前端、Java 后端到 AWS 运维，都由我一人负责。

2026 年 11 至 12 月连续两个 14 天周期里，订单付款占比从 28.0% 升到 43.4%。[看案例 →](portfolio/commerce/README.md)

### Minato

[![Minato：为有田烧寻找海外买家的地图](profile/minato.jpg)](https://minato-porcelain.grittyhero4096.chatgpt.site)

一个开源工具，帮日本中小厂商寻找海外买家并审批英文提案。同一套 Rust 核心既作为 Axum 加 SQLite 的服务端运行，也作为可离线使用的 WebAssembly 应用运行。

[免登录在线演示 →](https://minato-porcelain.grittyhero4096.chatgpt.site) · [源码](https://github.com/qw1840317740/minato)

### 支付并发实验

[![实验报告：一笔付款，两个进程](profile/payment-lab.png)](engineering-lab/README.zh.md)

两个 Java 进程通过 24 个 MySQL 连接同时确认同一笔付款。账本只写入一行，其余 23 次都安全地按重放处理，事务中途崩溃也能正确恢复。用虚构数据在 CI 上运行。

[源码和结果 →](engineering-lab/README.zh.md)

<br>

**技术栈** · TypeScript · Vue · React · Next.js · Java · Node.js · Rust · MySQL · PostgreSQL · Redis · Docker · AWS · Google Cloud

我每天和 AI 编程智能体一起工作，由我审查、测试并上线它们写的代码。为此做了两个小工具：[Whiplash](https://github.com/qw1840317740/whiplash) 和 [Branch Map](https://github.com/qw1840317740/branch-map)。
