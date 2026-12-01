# 用 EDA 检查训练前的 CSV

在 macOS arm64 上用 Python 3.14.6 运行了 `exploratory-data-analysis` 1.4 自带的 CSV 检查脚本。这个流程只需要 Python 标准库，拿到技能目录后可以离线运行。 [本次读取的技能版本](https://github.com/K-Dense-AI/scientific-agent-skills/tree/4c84072e38c381581b8217a314211d24cc20a4d3/skills/exploratory-data-analysis)

## 输入

每行是一条模拟设备的请求延迟观测。`device_id` 是虚构的设备编号，`split` 是训练或测试集合，`batch` 是采集批次，`latency_ms` 是毫秒数。样例同时包含空白、`NA` 和跨集合重复的设备。 [输入 CSV](latency.csv)

下表节选第 1、2、4 条记录。`NA` 表示缺失，`node-a` 在训练集和测试集中各出现一次。

| `device_id` | `split` | `batch` | `latency_ms` |
| --- | --- | --- | ---: |
| node-a | train | v1 | 120 |
| node-b | train | v1 | NA |
| node-a | test | v1 | 148 |

## 可复制的任务提示

```text
用 exploratory-data-analysis 检查 examples/eda-csv/latency.csv。
把 NA 和空白视为缺失，按 split 汇总 latency_ms 的缺失数，并检查同一个 device_id 是否横跨训练集和测试集。
报告扫描行数、缺失数和重叠设备数，并对照分析前后的文件 SHA-256。
```

## 实际结果

| 检查 | 输出 |
| --- | --- |
| 格式与扫描范围 | CSV，`automated_core`，共扫描 6 行 |
| `latency_ms` 缺失 | 2 / 6，训练集和测试集各 1 条 |
| 跨集合设备 | 1 台 |
| 跨集合批次 | 2 个 |
| 判定 | `potential_leakage_detected` |

运行前后的 SHA-256 一致。对于评估新设备表现的任务，下一步可按设备划分数据，再复查重叠。是否需要按批次隔离，取决于实际要评估的场景。

## 复跑

先取得上方链接所指版本的技能目录，将 `eda_skill_dir` 设为该目录的绝对路径。在本仓库根目录运行下方命令，输出为 JSON。

```bash
eda_skill_dir=/path/to/skills/exploratory-data-analysis
cd examples/eda-csv
python3 -B "$eda_skill_dir/scripts/capability_manifest.py" inspect latency.csv --root . --reveal-identifiers
python3 -B "$eda_skill_dir/scripts/missingness_leakage_audit.py" latency.csv \
  --root . --missing-token NA --group-column batch \
  --entity-column device_id --split-column split --reveal-identifiers
```

方法参考 Kassis、Agarwal、He、Patel 和 Brueckner（2026）的 Scientific Agent Skills。 [论文](https://arxiv.org/abs/2609.00065)
