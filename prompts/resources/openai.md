# ChatGPT 与 Codex 官方案例

核验于 2026-12-01。先按使用入口选择。ChatGPT 对话适合直接试提示词，Codex 案例包含代码库操作与验证，API 示例涉及调用代码与运行环境。

## ChatGPT 对话

| 官方资料 | 可以跟着做什么 |
| --- | --- |
| [ChatGPT 提示词最佳实践](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt) | 写清楚任务与背景，再按一项具体反馈修改下一轮提示。适合比较“帮我看看”和指定交付物后的差异。 |
| [ChatGPT 基础案例](https://academy.openai.com/en/public/clubs/work-users-ynjqu/resources/chatgpt-basics) | 从 Academy 的不同角色示例里选一个，比如整理资料或产生问题清单，换成自己的公开或虚构输入。 |
| [按角色选用例](https://academy.openai.com/public/clubs/work-users-ynjqu/resources/chatgpt-for-any-role) | 参考角色提示包，将一个常做的任务写成可重复的草稿、对照或复核流程。 |
| [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) | 用项目组织一组会反复使用的公开材料与指令，再单独描述每轮的交付目标。 |
| [学习模式](https://help.openai.com/en/articles/11780217-using-study-mode-in-chatgpt) | 拿一个知识点做分步问答或逐题测验，每次回答后再请求纠错和解释。页面说明了适用的对话入口。 |
| [深度研究](https://help.openai.com/en/articles/10500283-deep-research-in-chatgpt) | 提交一个需多来源核对的问题，给出范围、优先来源和报告格式，再用引文复核结论。 |

## Codex 与代码库对话

| 官方资料 | 可以跟着做什么 |
| --- | --- |
| [Chat、Work 与 Codex 提示指南](https://learn.chatgpt.com/docs/prompting) | 查看 Codex 章节的计划、验证、代码审查等场景，学习如何在对话中交代范围和成功条件。 |
| [Codex 最佳实践](https://learn.chatgpt.com/guides/best-practices) | 提供目标、相关文件和验证方式。先让 Agent 理解现有实现，再用测试输出和 diff 验收。 |
| [在 Codex 中提示 GPT-6.2](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra) | 看当前模型指南的任务描述方式，把长期约定与当次验收要求写到相应的位置。 |
| [用 AGENTS.md 提供项目约定](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | 从一个测试命令或目录边界开始，给长期重复的项目要求找一个共享位置。 |
| [用 Codex 迭代开发工作流](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex) | 用 Cookbook 的仓库案例了解怎样记录计划、决策与验证状态，让下一轮可以从证据继续。 |
| [在 Codex 中使用 Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) | 在支持该功能的入口，把多步目标写成能验证完成、有停止条件的任务。原文同时说明普通提示词何时就够用。 |
| [Codex 官方演示索引](https://developers.openai.com/learn/codex) | 按需选代码审查、界面开发、IDE 或 CLI 演示，找一条工作流在示例项目里练习。 |

## OpenAI API 与评估

| 官方资料 | 可以跟着做什么 |
| --- | --- |
| [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) | 学习组织指令、上下文与少量示例，把同一份样例的预期行为写清楚。 |
| [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) | 按示例定义 JSON Schema，再用正常、空字段和不符合预期的输入验证调用方处理逻辑。 |
| [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) | 为提取、分类或问答准备小样例集，按确定的规则比较改写前后的输出。 |
| [从 Prompt objects 迁移到代码](https://developers.openai.com/api/docs/guides/prompting/migrate-from-prompt-object) | 维护旧集成时，参考官方迁移例子把提示词纳入源码和版本管理。旧的可复用 Prompt objects 已于 2026-11-30 停用。 |

想直接试一轮，可以从同一个小任务开始，先请 Agent 给计划，再按测试结果追问。 [多轮对话练习](../workflows.md)
