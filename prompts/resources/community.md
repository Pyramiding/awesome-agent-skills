# GitHub 与社区 Prompt 实践

核验于 2026-12-01。条目链接到原项目、课程讲义或作者首发页面。库和指南适合查找结构，作者复盘适合观察多轮对话，评估工具适合记录版本之间的差异。

## GitHub 资源库

| 资源 | 类型 | 可以学什么 |
| --- | --- | --- |
| [prompts.chat](https://github.com/f/prompts.chat) | 社区投稿库 | 从公开投稿找写作、解释和整理等任务的起点。选一条后补齐自己的输入和验收条件，再看示例是否适合当前模型。 |
| [DAIR.AI Prompt Engineering Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | 开源指南与笔记本 | 按技术查找示例和原论文，也可沿 RAG、上下文组织和 Agent 主题往下读。跑旧笔记本前核对依赖和 API。 |
| [Awesome GitHub Copilot](https://github.com/github/awesome-copilot) | GitHub 维护的社区库 | 查看贡献者怎样把重复任务写成可复用的指令、Agent 或 Skill。关注任务输入、输出约定及工具依赖，移植时核对当前客户端格式。 |
| [12-Factor Agents · Own your prompts](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-02-own-your-prompts.md) | 开源工程实践 | 看作者如何把任务指令和输出约定放在应用可管理的位置。适合给已有 Agent 的提示词加版本记录，把多轮消息和预期行为绑到同一个测试上。 |

## Codex、Claude Code 与其他编程 Agent

| 资源 | 类型 | 可以学什么 |
| --- | --- | --- |
| [Matt Pocock · Real-world feature build with Claude Code](https://www.aihero.dev/real-world-feature-build-with-claude-code) | 作者实战讲解 | 观察怎样先通过追问补齐需求，再拆成可检查的工作项，并用 QA 反馈推动下一轮。移植时按团队习惯选择工单和验证工具。 |
| [AI Engineer · Matt Pocock 的现场工作流](https://www.youtube.com/watch?v=-QFHIoCo-Ko) | 原始演讲录像 | 对照长演示中的需求对话、实现与验证节奏。可先选其中一个阶段，记录人在哪一步提供决策、Agent 在哪一步提交证据。 |
| [Simon Willison · GIF 工具的对话注解](https://simonwillison.net/guides/agentic-engineering-patterns/gif-optimization/) | 作者案例 | 看一个可运行工具如何从初始要求发展到后续调整。练习时挑一个小需求，为每一轮写明保留的行为和新增的验收点。 |
| [Simon Willison · Codex 桌面端对话记录](https://simonwillison.net/2026/Nov/17/gpt62-astra-and-sol/) | 2026 年 11 月作者实测 | 读制作对比视频的初始请求、修改时长的后续指令，以及作者导出的对话。可借鉴尺寸、标签、时长等验收项，模型表现仅代表文中的任务。 |
| [Peter Steinberger · Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed) | 作者 Codex 复盘 | 阅读作者怎样提供问题上下文、在同一工作目录组织任务并查看改动。这是个人流程，权限和并行策略应按项目调整。 |
| [HumanLayer · Writing a good CLAUDE.md](https://www.humanlayer.dev/blog/writing-a-good-claude-md) | 团队经验 | 对照长期适用的仓库说明和某项任务才要读取的参考资料。可以把一段冗长说明拆成入口与专门文档，再核对初始会话能否找到关键检查命令。 |
| [MartinFowler.com · Context Engineering for Coding Agents](https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html) | 技术文章 | 系统对照当前对话、长驻项目指令、按需技能和隔离上下文。文中的客户端功能按发表时理解，实际配置以官方文档为准。 |
| [Cursor · Best practices for coding with agents](https://cursor.com/blog/agent-best-practices) | 产品团队工作流 | 有代码定位、计划、反馈和审阅的示例。即使用其他 Agent，也可以照着观察哪些信息放在第一轮、哪些反馈留到实现之后。 |

## 课程、讲义与可读案例

| 资源 | 类型 | 可以学什么 |
| --- | --- | --- |
| [DAIR.AI · 少样本提示](https://www.promptingguide.ai/zh/techniques/fewshot) | 中文指南 | 给分类或格式转换加上少量输入与输出对照。先保留一条训练示例中未出现的新输入，检查模型能否迁移。 |
| [Datawhale · 动手学大模型应用开发](https://github.com/datawhalechina/llm-universe) | 中文开源课程 | 从个人知识库练习走到检索、生成和效果评估。可用自编资料对照「没有找到证据」与「找到材料但答错」，运行时核对课程依赖。 |
| [Microsoft · Generative AI for Beginners 第 5 课](https://github.com/microsoft/generative-ai-for-beginners/blob/main/05-advanced-prompts/README.md) | GitHub 课程 | 围绕示例和输出约束逐步调整提示。可先阅读和改写示例，运行课件时按课程配置准备依赖和服务。 |
| [Hugging Face Agents Course · Messages and Special Tokens](https://huggingface.co/learn/agents-course/unit1/messages-and-special-tokens) | 课程讲义 | 理解界面里的一段话如何变成模型收到的系统、用户和助手消息。使用本地模型时核对其聊天模板。 |
| [GitHub Copilot · Generate unit tests](https://docs.github.com/en/copilot/tutorials/customization-library/prompt-files/generate-unit-tests) | 编辑器教程 | 从单次聊天迁移到带输入参数的测试生成任务。尝试两次给不同目标函数，检查生成的测试范围是否随参数变化。 |
| [A Prompt Pattern Catalog to Enhance Prompt Engineering with ChatGPT](https://arxiv.org/abs/2302.11382) | 研究预印本 | 用模式目录为改写、解释和澄清任务找设计思路。适合作为历史参考，效果用当前模型和自己的样例判断。 |

## 评估与验收

| 资源 | 类型 | 可以学什么 |
| --- | --- | --- |
| [Hamel Husain · Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) | 作者评估实践 | 从真实失败类别出发组织小评测。学习过程可用独立创建的练习数据，先把失败描述改成可判定的条件。 |
| [Hugging Face Cookbook · LLM-as-a-judge](https://huggingface.co/learn/cookbook/en/llm_judge) | 可运行笔记本 | 查看评分标准、候选输出与评分一致性怎样一起检查。用少量人工判断校对裁判模型，具体运行按笔记本的模型和依赖准备。 |
| [Promptfoo · Getting started](https://www.promptfoo.dev/docs/getting-started/) | 工具教程 | 用同一批输入跑 Prompt 对照，再用断言比较结果。可以从固定字段、预期文本和禁止生成多余字段等容易核对的输出要求开始。 |
| [Promptfoo · Test Agent Skills](https://www.promptfoo.dev/docs/guides/test-agent-skills/) | 工具教程 | 用同一项任务比较加载技能前后的表现，并检查运行中是否读取了技能。核对当前评估方式支持的客户端和可观测信号。 |

练习时可以先选一条工作流和一个固定输入，再写下预期输出。分享自己的结果时同时记录模型、工具配置、输入版本和实际验收情况。
