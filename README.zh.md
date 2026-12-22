<p align="right"><sub><a href="README.md">English</a> · <a href="README.ja.md">日本語</a> · <b>简体中文</b></sub></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile/hero-dark.png">
  <img src="profile/hero-light.png" alt="ISLANDO，全栈工程师。两个窗口：在浏览器里拆开一个真实 Solana 区块的 Lockstep，以及在营的跨境电商网店。">
</picture>

我开发并运营业务系统：网店、订单与采购工具、公司内部的自动化，从数据库一直做到上线运维。

<br>

**01 · 跨境电商网店**<br>
一家支持三种语言的在营网店，从 Vue 3 前端、Java 后端到 AWS 运维都由我一人负责。连续两个 14 天周期里，订单付款占比从 28.0% 升到 43.4%。[看案例 →](portfolio/commerce/README.md)

**02 · Lockstep**<br>
把一个真实的 Solana 区块在浏览器里拆开来看。编译成 WebAssembly 的 Rust 核心解析全部 1,695 笔交易并验证每个签名，找出争抢同一账户的交易，再用 1 到无限个线程重放整个区块，画面用不依赖 3D 库的 WebGL2 绘制。无限线程比单线程快 6.6 倍，一条 19 笔交易依次等待的链决定了上限。开发中大量使用了 AI 编程工具。<!-- live link --> 在线演示：即将上线

**03 · 支付并发实验**<br>
24 个连接同时确认同一笔付款，账本只写入一行，事务中途崩溃也能正确恢复。用虚构数据在 CI 上运行。[看结果 →](engineering-lab/README.zh.md)

<br>

<sub>Vue · React · Next.js · Java · Node.js · Rust · MySQL · PostgreSQL · AWS<br>
我每天和 AI 编程智能体一起工作，由我审查、测试并上线它们写的代码。为此做了两个小工具：<a href="https://github.com/qw1840317740/whiplash">Whiplash</a> · <a href="https://github.com/qw1840317740/branch-map">Branch Map</a></sub>
