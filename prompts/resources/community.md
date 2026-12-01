# GitHub 与社区 Prompt 实践

链接核验日期为 2026-12-01。资源指向项目仓库、课程讲义或作者发布的案例。想找提示词写法，可以从资源库和指南入手。想看多轮协作，可以读作者的对话记录和复盘。想比较改写前后的效果，可以直接查评估案例。

## GitHub 资源库

| 资源 | 类型 | 练习建议 |
| --- | --- | --- |
| [prompts.chat](https://github.com/f/prompts.chat) | 社区投稿库 | 选一条写作、解释或整理任务的提示词，补上自己的输入和验收条件，再用目标模型测试。 |
| [DAIR.AI Prompt Engineering Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | 开源指南与 Notebook | 按技术查找示例和原论文，也可顺着 RAG、上下文组织或 Agent 主题继续阅读。运行早期示例前，先核对依赖和 API。 |
| [Awesome GitHub Copilot](https://github.com/github/awesome-copilot) | GitHub 维护的社区库 | 查看如何把重复任务写成指令、Agent 或 Skill。选定示例后，核对所需输入、输出、工具依赖和目标客户端的文件格式。 |
| [12-Factor Agents · Own your prompts](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-02-own-your-prompts.md) | 开源工程实践 | 参考作者的做法管理任务指令和输出约定。可为已有提示词保留版本记录，并把多轮消息和预期行为写进同一组测试。 |

## Codex、Claude Code 与其他编程 Agent

| 资源 | 类型 | 练习建议 |
| --- | --- | --- |
| [Matt Pocock · Real-world feature build with Claude Code](https://www.aihero.dev/real-world-feature-build-with-claude-code) | 作者实战讲解 | 看作者如何靠追问明确需求、拆分可验证的工作项，并根据测试反馈逐轮调整。实践时可沿用团队已有的工单和验证工具。 |
| [AI Engineer · Matt Pocock 的现场工作流](https://www.youtube.com/watch?v=-QFHIoCo-Ko) | 现场演讲录像 | 从需求、实现和验证中选一个阶段观看，记下哪些决定由人作出，以及 Agent 用什么证据交付结果。 |
| [Simon Willison · GIF 工具的对话注解](https://simonwillison.net/guides/agentic-engineering-patterns/gif-optimization/) | 作者案例 | 顺着作者的对话阅读工具怎样从初版走到后续修订。自己练习时，为每一轮写清需要保留的行为和新增验收条件。 |
| [Simon Willison · Codex 桌面端对话记录](https://simonwillison.net/2026/Nov/17/gpt62-astra-and-sol/) | 2026 年 11 月作者实测 | 对照制作视频的初始请求、调整时长的追问和导出的对话。可借鉴尺寸、标签和时长等验收条件，文中结果来自这一个任务。 |
| [Peter Steinberger · Shipping at Inference-Speed](https://steipete.me/posts/2025/shipping-at-inference-speed) | 作者 Codex 复盘 | 看作者如何提供背景、在同一工作目录安排任务并检查改动。借鉴个人工作流时，按自己的项目设置权限和并行方式。 |
| [HumanLayer · Writing a good CLAUDE.md](https://www.humanlayer.dev/blog/writing-a-good-claude-md) | 团队经验 | 参考文中对仓库约定和任务资料的组织方式，把可复用的入口与详细参考分开，再检查新会话能否找到关键命令。 |
| [MartinFowler.com · Context Engineering for Coding Agents](https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html) | 技术文章 | 对照当前对话、长期项目指令、按需加载的 Skills 和独立上下文各自适合存放什么。客户端的配置方式可查对应官方文档。 |
| [Cursor · Best practices for coding with agents](https://cursor.com/blog/agent-best-practices) | 产品团队工作流 | 对照定位代码、制定计划、反馈和审阅的例子。尝试把任务背景放进第一轮，再根据实现结果提出具体反馈。 |

## 课程、讲义与可读案例

| 资源 | 类型 | 练习建议 |
| --- | --- | --- |
| [DAIR.AI · 少样本提示](https://www.promptingguide.ai/zh/techniques/fewshot) | 中文指南 | 给分类或格式转换任务补上少量输入与输出示例，再用一条未出现在提示词中的新输入检查效果。 |
| [Datawhale · 动手学大模型应用开发](https://github.com/datawhalechina/llm-universe) | 中文开源课程 | 从搭建个人知识库入手，练习检索、生成和评估。用自拟资料做两种样例，分别观察检索不到证据和找到证据后答错的情况。运行前可核对课程依赖。 |
| [Microsoft · Generative AI for Beginners 第 5 课](https://github.com/microsoft/generative-ai-for-beginners/blob/main/05-advanced-prompts/README.md) | GitHub 课程 | 从改写现有示例开始，逐步调整提示词中的示例与输出约束。需要运行时，按课件说明配置依赖和服务。 |
| [Hugging Face Agents Course · Messages and Special Tokens](https://huggingface.co/learn/agents-course/unit1/messages-and-special-tokens) | 课程讲义 | 对照系统、用户和助手消息如何按聊天模板传给模型。用本地模型时，可以检查所用模型的模板。 |
| [GitHub Copilot · Generate unit tests](https://docs.github.com/en/copilot/tutorials/customization-library/prompt-files/generate-unit-tests) | 编辑器教程 | 把一次测试生成任务写成带输入参数的提示词。依次指定两个不同的目标函数，检查生成的测试是否各自覆盖指定函数。 |
| [A Prompt Pattern Catalog to Enhance Prompt Engineering with ChatGPT](https://arxiv.org/abs/2302.11382) | 研究预印本 | 从模式目录中选一种改写、解释或澄清任务的写法，用现有模型和独立样例检查效果。 |

## 评估与验收

| 资源 | 类型 | 练习建议 |
| --- | --- | --- |
| [Hamel Husain · Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) | 作者评估实践 | 参考作者如何按失败类型组织小评测，再用自拟样例把失败描述改写成可判定的条件。 |
| [Hugging Face Cookbook · LLM-as-a-judge](https://huggingface.co/learn/cookbook/en/llm_judge) | 可运行 Notebook | 给候选输出设定评分标准，用少量人工评分检查与裁判模型是否一致。运行条件见 Notebook。 |
| [Promptfoo · Getting started](https://www.promptfoo.dev/docs/getting-started/) | 工具教程 | 用同一批输入比较提示词的不同版本，先为固定字段、预期文本和允许出现的字段写断言。 |
| [Promptfoo · Test Agent Skills](https://www.promptfoo.dev/docs/guides/test-agent-skills/) | 工具教程 | 用同一项任务比较启用 Skill 前后的表现，并检查 Agent 在执行中是否读取了它。客户端支持和可记录的运行证据见原文。 |

先选一条工作流、一份固定输入和一组预期结果。分享练习时，可以附上模型版本、工具配置、输入版本和验收结果，方便别人复现。
