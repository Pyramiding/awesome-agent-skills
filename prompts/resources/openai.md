# ChatGPT 与 Codex 官方案例

链接核验日期为 2026-12-01。练习提示词和追问可从 ChatGPT 开始。在代码库中练习定位、修改和验证时，参考 Codex 案例。要把提示词接入程序，可查看 API 调用、结构化输出和评估示例。

## ChatGPT 对话

| 官方资源 | 练习建议 |
| --- | --- |
| [ChatGPT 提示词最佳实践](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt) | 从「帮我看看」开始，逐轮补充背景、交付物或一项具体反馈。比较每次补充对结果的影响。 |
| [ChatGPT 基础案例](https://academy.openai.com/en/public/clubs/work-users-ynjqu/resources/chatgpt-basics) | 选一个角色示例，例如整理资料或拟定问题清单，用公开材料或自拟输入演练。 |
| [按角色选用例](https://academy.openai.com/public/clubs/work-users-ynjqu/resources/chatgpt-for-any-role) | 参考各角色的提示词，把一项常做的任务整理成可复用的起草、对照或复核流程。 |
| [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) | 把反复使用的公开材料和指令放进项目，再在每轮对话中说明交付目标。 |
| [学习模式](https://help.openai.com/en/articles/11780217-using-study-mode-in-chatgpt) | 围绕一个知识点做分步问答或逐题测验。每次作答后，请模型指出错处并解释原因。适用入口见原文。 |
| [深度研究](https://help.openai.com/en/articles/10500283-deep-research-in-chatgpt) | 提交一个需要多个来源交叉核对的问题，说明范围、优先查阅的来源和报告格式，再循引用复核结论。 |

## Codex 与代码库对话

| 官方资源 | 练习建议 |
| --- | --- |
| [Chat、Work 与 Codex 提示指南](https://learn.chatgpt.com/docs/prompting) | 从 Codex 章节选一个规划、验证或代码审查场景，练习交代任务范围和验收条件。 |
| [Codex 最佳实践](https://learn.chatgpt.com/guides/best-practices) | 给出目标、相关文件和验证方式。先让 Agent 说明现有行为，完成修改后用测试输出和代码差异验收。 |
| [在 Codex 中提示 GPT-6.2](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra) | 参考这份模型指南组织任务。把长期约定写进项目说明，把本轮验收条件写进对话。 |
| [用 AGENTS.md 提供项目约定](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | 从一个测试命令或允许修改的目录范围开始，把跨任务复用的约定写入项目说明。 |
| [用 Codex 迭代开发工作流](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex) | 参考 Cookbook 案例记录计划、决策和验证结果，让下一轮能从上次的进度继续。 |
| [在 Codex 中使用 Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) | 在支持 Goals 的入口，为多步任务写清可验证的完成条件和停止条件。原文给出了选择普通提示词的场景。 |
| [Codex 官方演示索引](https://developers.openai.com/learn/codex) | 浏览代码审查、界面开发、IDE 或 CLI 演示，选一项工作流在示例项目中练习。 |

## OpenAI API 与评估

| 官方资源 | 练习建议 |
| --- | --- |
| [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) | 组织指令、上下文和少量示例。给同一份输入写出预期行为，再用它检验改写后的提示词。 |
| [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) | 按示例定义 JSON Schema，再用正常、缺少字段和异常的样例检查调用端处理逻辑。 |
| [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) | 为提取、分类或问答准备小样本集，按固定规则比较提示词改写前后的输出。 |
| [从 Prompt objects 迁移到代码](https://developers.openai.com/api/docs/guides/prompting/migrate-from-prompt-object) | 旧的可复用 Prompt objects 已于 2026-11-30 停用。维护已有集成时，可参考示例把提示词纳入源码和版本管理。 |

可以用同一个小任务试三轮。先请 Agent 列计划，再实施并运行测试，最后根据测试结果追问。 [多轮对话练习](../workflows.md)
