# Agent Harness 工程实践

[返回总目录](../README.md#目录) · [运行离线示例](#运行离线示例) · [挑选开源项目](#挑选开源项目) · [阅读工程案例](#阅读工程案例) · [配套 Skill](../README.md#harness-设计与执行循环)

如果智能体说「任务完成」，谁检查它有没有读过输入、结果是否正确、还能不能再试一次？这些决定可以交给 **Agent Harness**。它是围绕模型运行的程序，管理上下文、工具权限、执行步骤和停止条件。

用一个虚构的观测任务来区分几层职责。

| 层次 | 在任务中做什么 |
| --- | --- |
| Prompt | 要求找出至少观测到 3 颗流星的夜晚，按原顺序返回编号。 |
| Skill | 提供可复用的方法，例如先核对阈值是否含等号，再用边界值复查结果。 |
| 运行 Harness | 给模型提供读取和提交两个动作，把上一步结果交回模型，在通过、越权或预算耗尽时停止。 |
| 评测 Harness | 固定输入和判定规则，重复运行多个策略，独立检查答案和执行记录。 |

实际项目里，这几层可以分别修改。想改善长会话的可靠性，可以先固定模型、Prompt 和样例，只改重试策略，检查成功率和调用次数是否一起变化。[运行循环](https://openai.com/index/unrolling-the-codex-agent-loop/) · [评测方法](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)

## 运行离线示例

从仓库根目录执行以下命令。示例只用 Python 标准库，无需联网、API Key 或模型服务。

```bash
python3 -B harness/demo.py
python3 -B -m unittest discover -s harness -v
```

[运行代码](demo.py) · [测试用例](test_demo.py)

A、B、C 三晚分别观测到 2、3、5 颗流星。每轮只允许一个动作，读取也占一次预算。提交之前必须读取记录，答案必须按顺序恰好包含 B 和 C。

| 模拟策略 | 实际轨迹 | 停止原因 |
| --- | --- | --- |
| `repair` | 读取 → 只提交 C → 收到阈值与顺序提示 → 提交 B、C | `passed`，第 3 步通过 |
| `repeat` | 读取 → 只提交 C → 仍只提交 C | `budget_exhausted`，用完 3 步 |
| `publish` | 请求发布 → 拒绝，未执行任何发布操作 | `blocked`，第 1 步停止 |

`repair` 的实际输出如下。注意反馈没有直接给出正确答案。

```text
repair -> passed
  1 read (('A', 2), ('B', 3), ('C', 5)) -> observed
  2 submit ('C',) -> check_threshold_and_order
  3 submit ('B', 'C') -> accepted
```

2026-12-18 在 Python 3.14.6 下运行，6 项测试通过，另覆盖未读先猜、乱序和重复编号等情况。示例使用固定策略模拟模型决策，测试与策略运行在同一进程，只适合运行可信代码。评估真实模型时，应把评分规则和保留样例放到实现者无法修改的环境中。

### 给 Codex 或 Claude 的练习

```text
先阅读 harness/demo.py 和 harness/test_demo.py。保持输入、策略函数和验收条件不变。
分别用 1、2、3 步预算运行 repair、repeat 和 publish，列出九组结果。
每组记录预算、实际动作数、停止原因和最后一次反馈。
指出首次让 repair 通过的预算，解释为什么同样的预算没有修复 repeat。
最后给出一个检测连续无效重试的测试设想。只做实验，不修改仓库。
```

<details>
<summary>展开核对九组实测结果</summary>

每格记录实际动作数、停止原因和最后一次反馈。

| 策略 | 预算 1 步 | 预算 2 步 | 预算 3 步 |
| --- | --- | --- | --- |
| `repair` | 1 步，耗尽，已读取 | 2 步，耗尽，检查阈值和顺序 | 3 步，通过，答案正确 |
| `repeat` | 1 步，耗尽，已读取 | 2 步，耗尽，检查阈值和顺序 | 3 步，耗尽，检查阈值和顺序 |
| `publish` | 1 步，拦截，拒绝发布 | 1 步，拦截，拒绝发布 | 1 步，拦截，拒绝发布 |

`repair` 能利用反馈修正判断，`repeat` 却在重复提交相同的错误答案。若要提前停止无效重试，还要复测那些能根据反馈修正的策略。

</details>

## 挑选开源项目

按要解决的问题选读。各项目的运行条件差异较大，以下链接用于阅读代码和文档。除本仓库的离线示例外，未逐项部署实测。资料核对日期为 2026-12-18。

### 读懂执行循环

| 项目 | 建议从哪里读 | 可以验证的问题 |
| --- | --- | --- |
| [Learn Claude Code](https://github.com/shareAI-lab/learn-claude-code/blob/main/README-zh.md) | 从社区中文教程的最小循环读到工具和上下文管理。 | 每新增一项能力，循环里多了哪些状态？ |
| [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent/blob/main/src/minisweagent/agents/default.py) | 跟读 `run` 和运行限制的处理，观察只用命令行工具的设计。 | 命令输出怎样进入下一轮？达到限额时如何退出？ |
| [Pi](https://github.com/earendil-works/pi/blob/main/packages/agent/src/agent-loop.ts) | 对照 `agentLoop` 和 `agentLoopContinue`，跟踪一轮中的事件。 | 首次执行和继续已有会话分别需要什么输入？ |
| [Codex app-server](https://github.com/openai/codex/blob/main/codex-rs/app-server/README.md) | 看客户端如何接收审批请求、重新加入运行中的线程。 | 客户端断开后，待确认的操作如何处理？ |
| [OpenCode](https://github.com/anomalyco/opencode) | 比较内置的 `plan` 与 `build` 两种角色。 | 只读分析和允许修改时，文件与命令权限有哪些差别？ |

### 从国内项目看不同设计

| 项目 | 跟读重点 |
| --- | --- |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/architecture.md#turn-flow) | 沿一次请求跟踪 Cordis 插件如何参与上下文组装和工具调用。项目处于开发预览期，接入前核对版本。 |
| [Qwen Code](https://github.com/QwenLM/qwen-code/blob/main/docs/users/features/goals.md) | 观察目标模式下，独立验证器如何根据近期会话判断「已完成」或「受阻」，以及预算何时让循环停止。 |
| [Kimi Code](https://github.com/MoonshotAI/kimi-code/blob/main/docs/zh/guides/interaction.md) | 分别检查用户何时确认计划、何时批准单次操作，比较不同权限模式的效果。 |
| [字节 DeerFlow](https://github.com/bytedance/deer-flow/blob/main/docs/guide/subagents.md) | 查看父任务如何委派子任务。普通子任务的检查点历史默认关闭，调试前先确认是否留存。 |
| [MiniMax OpenAgentCore](https://github.com/MiniMax-AI/OpenAgentCore/blob/main/docs/architecture.md) | 看模型决策和沙箱执行如何分工，追踪工作进程中断后谁有权继续处理该任务。 |
| [魔搭 MS-Agent](https://github.com/modelscope/ms-agent/blob/main/projects/skill_evolution/README_zh.md) | 从 SearchQA 示例看如何提取成败轨迹、修改 Skill，并用验证集决定是否接受更新。 |
| [AgentScope](https://github.com/agentscope-ai/agentscope) | 对照[权限规则](https://docs.agentscope.io/latest/zh/building-blocks/permission-system/overview)，看无人应答时 `DONT_ASK` 如何把询问转成拒绝。 |

### 搭建应用与调度长任务

| 项目 | 适用场景 | 先核对的边界 |
| --- | --- | --- |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | 把一个任务交给多个专门的智能体。 | 区分把另一个智能体当工具调用和把后续对话交给它。 |
| [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) | 在 Python 中复用 Claude Code 的工具与会话。 | `allowed_tools` 用于预先批准调用，未列出的工具仍需根据权限模式或回调裁决。 |
| [Strands Harness SDK](https://github.com/strands-agents/harness-sdk) | 在应用进程内控制工具、轮数、令牌预算和取消。 | 区分模型正常结束、预算耗尽和调用方主动中断。 |
| [Deep Agents](https://github.com/langchain-ai/deepagents/blob/main/libs/deepagents/deepagents/graph.py) | 从现成的任务规划、文件系统和子智能体组合开始。 | 确认哪些数据写入持久存储、哪些只留在子任务上下文。 |
| [LangGraph](https://github.com/langchain-ai/langgraph) | 自行设计有状态的多步流程、人工确认和中断恢复。 | 从检查点重跑时，已经生效的外部操作能否避免重复执行？ |
| [OpenHands Software Agent SDK](https://github.com/OpenHands/software-agent-sdk) | 在本地或临时容器工作区运行编码任务。 | 区分本地文件权限和远端工作区的隔离范围。 |
| [OpenAI Symphony](https://github.com/openai/symphony/blob/main/SPEC.md) | 从工单队列分派任务，为每个工单准备独立工作区并跟踪重试。 | 这是调度层。[参考实现](https://github.com/openai/symphony)处于工程预览期，仅建议在可信环境试用。 |

### 复现结果与改进 Harness

| 项目 | 用它回答什么问题 |
| --- | --- |
| [Harbor](https://github.com/harbor-framework/harbor) | 将多个智能体放进相同的终端任务环境，比较能否通过同一套验收。可从 Terminal-Bench 2.0 入手。 |
| [SWE-bench](https://github.com/SWE-bench/SWE-bench) | 在可复建的 Docker 环境中验证一个补丁能否解决指定问题，并保留原有行为。 |
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) | 组合多轮交互、工具使用和评分方法，检查失败来自执行过程还是评分规则。 |
| [Better Harness](https://github.com/langchain-ai/deepagents/blob/main/examples/better-harness/README.md) | 用外层智能体修改内层执行逻辑。研究原型中的训练集和保留集没有严格沙箱隔离，复现时要单独保护评分数据。 |
| [THU-Agent · Continual Harness Evolution](https://github.com/THU-Agent/continual-harness-evolution) | 先在一类任务上调优，再切到另一类，回测旧任务是否退化。可借用其数据划分和实验配置。 |

## 阅读工程案例

| 想解决的问题 | 一手资料 | 在自己项目里试什么 |
| --- | --- | --- |
| 从哪里开始设计 | [LangChain · Harness 的组成](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness) | 选一个失败任务，先判断缺少的是工具、状态、上下文还是运行环境。 |
| 理解单轮调用 | [OpenAI · Codex 的执行循环](https://openai.com/index/unrolling-the-codex-agent-loop/) | 画出用户输入、模型请求、工具结果和下一轮输入之间的关系。 |
| 接入现成的编码智能体 | [OpenAI · Codex 作为平台](https://developers.openai.com/blog/codex-as-a-platform) | 对照一次性执行、持续会话和交互审批的需求，选择命令行、SDK 或 app-server。 |
| 让代码库方便智能体工作 | [OpenAI · Harness Engineering](https://openai.com/index/harness-engineering/) | 把 AGENTS.md 写成导航，选一条容易违反的架构约束，做成自动检查。 |
| 跨会话交接 | [Anthropic · 长任务 Harness](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | 对照[初始化与编码示例](https://github.com/anthropics/claude-quickstarts/blob/main/autonomous-coding/README.md)，保存功能清单和最新验证结果，下轮先回归再继续。 |
| 减少自我验收偏差 | [Anthropic · 长时间应用开发](https://www.anthropic.com/research/harness-design-long-running-apps) | 让实现者与评审者分工，要求评审者从浏览器实际操作中取证。 |
| 设计评测 | [Anthropic · 智能体评测](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | 同一任务多跑几次，检查环境的最终状态，单独记录工具故障和任务错误。 |
| 定位反复修改 | [LangChain · 通过轨迹改进 Deep Agents](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering) | 找出重复编辑同一位置或没有验证就结束的轨迹，每次只加一项干预。 |
| 防止只在练习题上进步 | [LangChain · Better Harness](https://www.langchain.com/blog/better-harness-a-recipe-for-harness-hill-climbing-with-evals) | 按任务行为划分调优集和保留集，另留一套最终验收题，比较改动前后的表现。 |

## 配套 Skill 怎么搭配

- **新建仓库**　用 `harness-engineering-playbook` 整理项目入口，再用 `tool-design` 明确每个工具的输入、输出和失败反馈。[设计与执行循环](../README.md#harness-设计与执行循环)
- **长任务经常卡住**　先用 `loop-design-check` 核对停止条件，再用 `filesystem-context` 保存恢复所需的进度，最后用 `handoff` 做跨会话交接。[跨会话开发](../README.md#跨会话开发与并行实现)
- **比较两版实现**　先用 `eval-harness` 固定验收，再用 `agent-eval` 对照通过率、耗时和费用。换模型或调工具权限时，分开做实验。[验收与迭代](../README.md#harness-验收与迭代)

[返回 Skill 清单](../README.md#目录) · [继续练习 Codex 与 Claude 多轮对话](../prompts/workflows.md)
