# ISLANDO · 全栈 Web 开发与 AI 编程工具

**简体中文** · [日本語](README.ja.md) · [English](README.en.md)

我负责网站从需求梳理、界面设计、前后端开发到部署和上线维护的全过程。我的工作涉及 3D 产品定制、电商结算和跨境业务系统，多个网站仍在运营。

## 网站与业务系统

以下项目以功能介绍为主，省略了公司名称、网址和内部数据。

### 3D 产品定制网站 · Three.js、WebGL、Firebase Hosting

客户可以在浏览器里切换包装材质和颜色，上传自己的 Logo，直接在模型上拖动调整位置。确认设计后，所选配置会自动填入询价内容，客户不用再逐项描述。

我把询价流程和 3D 渲染分开处理。即使设备不支持 WebGL，客户仍然可以选择规格并发起询价。网站通过 GitHub Actions 自动部署到 Firebase Hosting。

### 电商网站与订单后台 · Next.js、TypeScript、React

我开发了商品搜索、收藏、结算和订单管理功能。结算时，服务端从商品目录重新读取单价，结合数量、运费、税费和优惠券计算应付金额。即使购物车页面显示的是旧价格，订单也按服务端的当前价格计算。

### 更多 Web 项目

- **多语言汽车服务网站** · 用 Next.js 和 next-intl 开发多语言页面。客户提交车型和购车需求后，系统校验表单、保存询盘并发送邮件通知。后台可查看每条询盘的报价和确认状态。
- **B2B 批发网站** · 开发品牌与商品目录、收藏和批量采购询价功能。每次询价生成唯一编号，网页回执、数据库记录和通知邮件使用同一编号，方便业务人员核对。
- **AI 辅助客户开发工具** · 将潜在客户检索、网站资料整理、匹配度评分和邮件起草整合到一个工作台。业务人员可以逐条查看草稿、给出改写要求，再决定是否发送。

## 公开项目 · AI 编程工具

| 项目 | 解决的问题 | 技术 |
| --- | --- | --- |
| [Whiplash](https://github.com/qw1840317740/whiplash) | AI 说任务完成了，怎样检查它是否真的做完？ | Python、Claude Code、Codex、GitHub Actions |
| [Branch Map](https://github.com/qw1840317740/branch-map) | 讨论过多个方案后，怎样找回当初做决定的依据？ | Python、Graphviz、JavaScript、Markdown |

### Whiplash · 在代理收工前自动验收

我把项目的验收条件写成可执行的命令。比如修复一个缺陷时，先约定要通过的回归测试。代理准备结束任务时，Stop Hook 检查清单并运行配置好的命令。即使代理已经勾完了所有事项，只要测试还没通过，它就会收到继续处理的提示。

**哪个会话该收到这条提示？**

在同一目录里，一个会话可能在修测试，另一个只是在改 CSS。Codex 会在多个会话中列出已安装的工具。仅凭对话中出现过 `whiplash` 就认领任务，可能会打断改 CSS 的人。

针对从终端启动、尚未绑定会话的任务，回归测试覆盖了三种情况。

| 对话记录 | 预期行为 |
| --- | --- |
| 只讨论 CSS | 放行，保留任务 |
| 自动列出 Whiplash 的工具说明 | 放行，保留任务 |
| 实际调用 `whiplash.py status`，清单仍未完成 | 绑定该会话，提示继续 |

[会话判断逻辑](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/skills/whiplash/scripts/whiplash.py#L335-L354) · [回归测试](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L220-L235) · [持续集成记录](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml)

### Branch Map · 保留决策依据，跨会话继续讨论

假设只有四周时间验证一个报价工具。做网页导入、先帮客户人工整理、让客户填表，哪条路值得先试？

在[这个演练](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-map.md)里，客户愿意发旧报价，但不愿填长表。于是表格换了用途，留给团队内部对照字段。团队约定，先抽取五份报价。至少四份能共用一套字段，再开发网页导入功能。

Branch Map 用稳定的路线编号把证据和决定连起来。保存成 Markdown 后，下次可以直接回到“人工整理”这条路线，继续验证字段是否通用。

**实时预览要更新，聊天里的旧图也要保留。** 渲染器从同一份数据生成 PNG 和 SVG，根据内容计算版本号。聊天引用带版本号的快照，预览页读取固定文件名。文件写完后再替换，避免浏览器读到只写了一半的图片。

[渲染与快照实现](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L62-L98) · [从初始讨论到恢复会话](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-workflow.md)
