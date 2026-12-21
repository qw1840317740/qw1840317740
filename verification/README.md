# Branch Map · HTTP preview check

[English Profile](../README.md) · [日本語](../README.ja.md) · [简体中文](../README.zh.md)

Run a local integration check on the public Branch Map project. It uses a temporary directory, a loopback HTTP server and synthetic data.<br>
公開版の Branch Map を架空のデータで検証します。アカウント、API キー、非公開のコードは不要です。<br>
这个脚本用虚构数据测试公开版 Branch Map。无需账号、API 密钥或公司代码。

## Run

Requires Git, Python 3.9+ and the Graphviz `dot` executable on PATH. From a fresh working directory, run the following commands.

```sh
git clone --depth 1 https://github.com/qw1840317740/qw1840317740.git profile
git clone https://github.com/qw1840317740/branch-map.git
git -C branch-map switch --detach 435f3536110cf5906a5d162e7ff066fdfcb63b8a
python3 profile/verification/check_preview.py branch-map
```

## Expected output

```text
PASS  First view 200, unchanged 304 with an empty body
PASS  Edited map 200 with a new ETag, original PNG unchanged
PASS  Invalid edge rejected, last good preview preserved
```

| Check | 中文 | 日本語 |
| --- | --- | --- |
| Conditional request | 客户端携带旧版本标识再次请求，内容未变时不重复传输正文。 | 更新がなければ本文を再送せず、304 を返します。 |
| Revision | 修改节点后返回新版本，原 PNG 快照的字节保持不变。 | ノードを変更すると新版が返り、旧画像はバイト単位で一致します。 |
| Error handling | 连线指向不存在的节点时拒绝渲染，仍可读取上一版预览。 | 存在しないノードへの接続は拒否され、直前のプレビューを引き続き取得できます。 |

[Check source](check_preview.py) · [Renderer and HTTP server](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/branch_map.py#L74-L138) · [Browser client](https://github.com/qw1840317740/branch-map/blob/435f3536110cf5906a5d162e7ff066fdfcb63b8a/skills/branch-map/scripts/preview.html#L52-L70)

This check exercises the renderer and HTTP endpoints. It does not launch a browser or run the private web applications described on the profile.

## Recreate the screenshot

[截图输入数据 / サンプルデータ / Sample data](quote.json) · [实际画面 / 実行画面 / Captured preview](../portfolio/branch-map.png) · [Whiplash](whiplash.md)

Run these commands from the same directory as above. Open the local address printed below in your browser. Stop the server with Ctrl+C. Layout and fonts can vary by system.

```sh
python3 branch-map/skills/branch-map/scripts/branch_map.py render profile/verification/quote.json preview-output
python3 branch-map/skills/branch-map/scripts/branch_map.py serve preview-output --host 127.0.0.1 --port 3000
```

[http://127.0.0.1:3000](http://127.0.0.1:3000)

The figures in this map are sample decision criteria for a fictional quote workflow. They are not usage statistics.
