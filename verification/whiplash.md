# Whiplash · Local test report

[English Profile](../README.md) · [日本語](../README.ja.md) · [简体中文](../README.zh.md) · [Source](https://github.com/qw1840317740/whiplash/tree/3b433921f8a557b60cc69c05a6e2fdb43b951482)

![Whiplash local test report](../portfolio/whiplash.png)

The image shows a formatted report of 43 local tests. The three rows are a separate walkthrough using simulated events and the real Stop hook. No live model was involved.

ローカルで実行した 43 件のテスト結果です。下の 3 つの状態は別途、模擬イベントを実際の Stop フックに渡した結果です。オンラインモデルは使用していません。

报告汇总了本地运行的 43 项测试。下方三个状态来自单独的模拟演练，调用了真实的 Stop Hook。没有连接在线模型。

## Run the suite

Use Git and Python 3.12. Run the commands from a fresh directory.

```sh
git clone https://github.com/qw1840317740/whiplash.git
git -C whiplash switch --detach 3b433921f8a557b60cc69c05a6e2fdb43b951482
cd whiplash
python3 -m unittest discover -s tests -v
```

## Reproduce the three states

From that same checkout, the following Python example uses the project's temporary test fixture. The arithmetic is synthetic.

```python
import sys

sys.path.insert(0, "tests")
from test_whiplash import WhiplashTest

case = WhiplashTest()
case.setUp()
try:
    case.init("--verify", "python3 check.py")
    script = case.dir / "check.py"
    script.write_text('assert 900 * 2 == 2400, "Wrong subtotal"\n')
    done = "<whiplash>DONE</whiplash>"
    case.write_plan("- [x] Add checkout\n- [ ] Test subtotal\n")
    print(case.stop(done))
    case.write_plan("- [x] Add checkout\n- [x] Test subtotal\n")
    print(case.stop(done))
    script.write_text('assert 1200 * 2 == 2400, "Wrong subtotal"\n')
    print(case.stop(done), case.state()["status"])
finally:
    case.tearDown()
```

[Tests for completion decisions](https://github.com/qw1840317740/whiplash/blob/3b433921f8a557b60cc69c05a6e2fdb43b951482/tests/test_whiplash.py#L84-L107) · [GitHub Actions](https://github.com/qw1840317740/whiplash/actions/workflows/test.yml)
