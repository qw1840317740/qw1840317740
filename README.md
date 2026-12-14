# ISLANDO · Web 开发与 AI 编程工具

**简体中文** · [日本語](README.ja.md) · [English](README.en.md)

我参与过多个正在运营的 Web 项目。这里选了两个公开项目，分别解决我在使用 AI 编程时遇到的两个问题。

| 项目 | 解决的问题 | 技术 |
| --- | --- | --- |
| [Whiplash](https://github.com/qw1840317740/whiplash) | AI 说任务完成了，怎样检查它是否真的做完？ | Python、Claude Code、Codex、GitHub Actions |
| [Branch Map](https://github.com/qw1840317740/branch-map) | 讨论过多个方案后，怎样找回当初做决定的依据？ | Python、Graphviz、JavaScript、Markdown |

## Whiplash · 在代理收工前自动验收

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

## Branch Map · 保留决策依据，跨会话继续讨论

假设只有四周时间验证一个报价工具。做网页导入、先帮客户人工整理、让客户填表，哪条路值得先试？

在[这个演练](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-map.md)里，客户愿意发旧报价，但不愿填长表。于是表格换了用途，留给团队内部对照字段。团队约定，先抽取五份报价。至少四份能共用一套字段，再开发网页导入功能。

Branch Map 用稳定的路线编号把证据和决定连起来。保存成 Markdown 后，下次可以直接回到“人工整理”这条路线，继续验证字段是否通用。

**实时预览要更新，聊天里的旧图也要保留。** 渲染器从同一份数据生成 PNG 和 SVG，根据内容计算版本号。聊天引用带版本号的快照，预览页读取固定文件名。文件写完后再替换，避免浏览器读到只写了一半的图片。

[渲染与快照实现](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L62-L98) · [从初始讨论到恢复会话](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/examples/quote-workflow.md)
