# 用 TDD 实现事件计数与去重

在 macOS arm64 上用 Codex 阅读技能，再用 Python 3.14.6 的 `unittest` 跑两轮测试。技能要求先固定调用方观察到的行为，每轮先运行一条会失败的测试。 [Matt Pocock 的 tdd](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/tdd/SKILL.md)

## 输入与接口

案例指定公开函数 `count_events_by_kind(events)`。每条事件有 `event_id` 和 `kind`。先验证不同 ID 各计一次，再模拟同一 ID 重放且类型改变，约定以第一条为准。

| 输入顺序 | 第一轮 | 第二轮 |
| --- | --- | --- |
| 1 | `evt-1 / opened` | `evt-1 / opened` |
| 2 | `evt-2 / closed` | `evt-1 / closed` |
| 3 | `evt-3 / opened` | `evt-2 / closed` |

## 可复制的任务提示

```text
用 tdd 在临时目录从空实现开始编写 count_events_by_kind(events)。
采用 examples/tdd-event-counts/test_event_counts.py 中的两组输入。先加按 kind 计数的测试，再加重复 event_id 只计首条的测试。
每轮先看到测试失败，再补上对应实现。保留两次断言差异和最终的 unittest 结果。
```

## 实际结果

| 行为 | 实现前的实际断言 | 修改后 |
| --- | --- | --- |
| 按类型统计不同 ID | `{} != {'opened': 2, 'closed': 1}` | 补上计数后，1 条测试通过 |
| 同一 ID 只计首条 | `{'opened': 1, 'closed': 2} != {'opened': 1, 'closed': 1}` | 补上去重后，2 条测试通过 |

在仓库根目录运行最终实现的两条测试。 [实现](event_counts.py) · [测试与输入](test_event_counts.py)

```bash
python3 -B -m unittest discover -s examples/tdd-event-counts -v
```

要复现红灯，可以在临时副本里先让函数返回空字典并只跑第一条测试，再换成只做类型计数的版本，观察第二条断言如何失败。

这个流程适合有明确输入和输出的业务规则。涉及数据库或队列时，可沿用先失败再实现的顺序，在对外接口补一个集成用例。
