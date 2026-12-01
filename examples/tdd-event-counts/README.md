# 用 TDD 实现事件计数与去重

这个案例在 macOS arm64 上用 Codex 参考 Matt Pocock 的 `tdd` Skill，再用 Python 3.14.6 的 `unittest` 跑两轮测试。每轮先为调用方能观察到的行为写一条测试，确认测试失败后再实现。 [使用的 Skill 版本](https://github.com/mattpocock/skills/blob/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/tdd/SKILL.md)

## 输入与接口

测试调用 `count_events_by_kind(events)`，每条虚构事件都有 `event_id` 和 `kind`。第一轮验证不同 ID 按类型各计一次。第二轮模拟同一 ID 以不同类型重放，预期只按第一次出现的类型计数。

| 输入顺序 | 第一轮 | 第二轮 |
| --- | --- | --- |
| 1 | `evt-1 / opened` | `evt-1 / opened` |
| 2 | `evt-2 / closed` | `evt-1 / closed` |
| 3 | `evt-3 / opened` | `evt-2 / closed` |

## 可复制的任务提示

```text
用 tdd 在临时目录从空实现开始编写 count_events_by_kind(events)。
采用 examples/tdd-event-counts/test_event_counts.py 中的两组输入。先加按 kind 计数的测试，再加重复 event_id 只计首条的测试。
每轮运行测试并确认失败后，再补上对应实现。记录两次断言的实际值、预期值和最终的 unittest 结果。
```

## 实际结果

| 行为 | 实现前的断言差异 | 修改后 |
| --- | --- | --- |
| 按类型统计不同 ID | `{} != {'opened': 2, 'closed': 1}` | 补上计数后，1 条测试通过 |
| 同一 ID 只计首条 | `{'opened': 1, 'closed': 2} != {'opened': 1, 'closed': 1}` | 补上去重后，2 条测试通过 |

## 复跑

在仓库根目录运行以下命令，检查最终实现能否通过两条测试。 [实现](event_counts.py) · [测试与输入](test_event_counts.py)

```bash
python3 -B -m unittest discover -s examples/tdd-event-counts -v
```

要复现两次失败，先在临时副本中让函数返回空字典，只跑第一条测试。再把函数改成只按类型计数，运行第二条测试，观察重复 ID 导致的断言差异。

这个流程适合输入和输出明确的规则。涉及数据库或队列时，可以沿用先确认测试失败再实现的顺序，在对外接口补一个集成用例。
