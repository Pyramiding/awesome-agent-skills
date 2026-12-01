# 用 EDA 检查训练前的 CSV

这个案例在 macOS arm64 上用 Python 3.14.6 运行了 `exploratory-data-analysis` 1.4 的 CSV 检查脚本。获取 Skill 目录后，只需用 Python 标准库即可离线运行。 [使用的 Skill 版本](https://github.com/K-Dense-AI/scientific-agent-skills/tree/4c84072e38c381581b8217a314211d24cc20a4d3/skills/exploratory-data-analysis)

## 输入

每行记录一台虚构设备的请求延迟。`device_id` 是设备编号，`split` 标记训练集或测试集，`batch` 是采集批次，`latency_ms` 是以毫秒计的延迟。CSV 用空白和 `NA` 模拟缺失值。 [样例 CSV](latency.csv)

下表节选第 1、2、4 条数据记录。可以看到 `node-b` 的延迟值缺失，`node-a` 在训练集和测试集中各出现一次。

| `device_id` | `split` | `batch` | `latency_ms` |
| --- | --- | --- | ---: |
| node-a | train | v1 | 120 |
| node-b | train | v1 | NA |
| node-a | test | v1 | 148 |

## 可复制的任务提示

```text
用 exploratory-data-analysis 检查 examples/eda-csv/latency.csv。
把 NA 和空白视为缺失，按 split 汇总 latency_ms 的缺失数，并检查同一个 device_id 是否横跨训练集和测试集。
报告扫描行数、缺失值个数和跨集合的设备数，并用 SHA-256 检查输入文件在分析前后是否一致。
```

## 实际结果

| 检查 | 输出 |
| --- | --- |
| 格式与扫描范围 | CSV，`automated_core`，共扫描 6 行 |
| `latency_ms` 缺失 | 6 条中有 2 条缺失，训练集和测试集各 1 条 |
| 跨集合设备 | 1 台 |
| 跨集合批次 | 2 个 |
| 判定 | `potential_leakage_detected` |

输入文件在运行前后的 SHA-256 一致。如果要评估模型在新设备上的表现，可以按设备划分数据，再检查训练集和测试集是否重叠。需要验证跨批次表现时，再检查批次是否重叠。

## 复跑

获取上方链接所指版本的 Skill 目录，将 `eda_skill_dir` 设为该目录的绝对路径。从本仓库根目录运行以下命令，两个脚本均输出 JSON。

```bash
eda_skill_dir=/path/to/skills/exploratory-data-analysis
cd examples/eda-csv
python3 -B "$eda_skill_dir/scripts/capability_manifest.py" inspect latency.csv --root . --reveal-identifiers
python3 -B "$eda_skill_dir/scripts/missingness_leakage_audit.py" latency.csv \
  --root . --missing-token NA --group-column batch \
  --entity-column device_id --split-column split --reveal-identifiers
```

方法参考 Kassis、Agarwal、He、Patel 和 Brueckner（2026）。 [Scientific Agent Skills 论文](https://arxiv.org/abs/2609.00065)
