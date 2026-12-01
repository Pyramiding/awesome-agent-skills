# Claude 官方 Prompt 资源

链接核验日期为 2026-12-01。以下资源均由 Anthropic 发布。在 Claude 对话中可以练习追问和修订，在 Claude Code 中可以练习定位、修改和验证代码。API 部分提供请求、响应和评估示例。

## Claude 对话与应用

| 主题 | 练习建议 | 官方入口 |
| --- | --- | --- |
| 提示词设计入门 | 给一项任务补上背景、读者和交付物，观察这些信息如何改变第一轮输出。 | [Claude 帮助中心](https://support.claude.com/en/articles/7996853-introduction-to-prompt-design) |
| 提示词改写示例 | 试着拆分步骤、给出示例或明确约束。每次调整一项，再用同一输入比较结果。 | [Anthropic 提示词实践文章](https://claude.com/resources/articles/best-practices-for-prompt-engineering) |
| Projects | 把反复使用的资料和指令放进项目。开启新对话时，指定本轮任务范围和所用资料。 | [经典 Projects 帮助](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) |
| 用原始数据复核统计 | 从公开报告选出待核对的数值，用原始数据重算，并列报告原值、重算结果和差异。 | [Claude Academy 案例](https://academy.claude.com/use-cases/verify-statistics-from-raw-data) |
| 自定义 Artifacts | 说明交互工具的用途和输入。看过初版后，选一个状态或交互提出修改要求。 | [Claude Academy 教程](https://academy.claude.com/tutorials/build-custom-artifacts-with-claude) |

## Claude Code

| 主题 | 练习建议 | 官方入口 |
| --- | --- | --- |
| 常见工作流 | 从定位代码、复现问题或补测试中选一项，用相应工作流检查 Agent 的操作和结果。 | [Common workflows](https://code.claude.com/docs/en/common-workflows) |
| 为任务设定验证方法 | 给出可执行的测试命令、复现步骤或预期输出。涉及多文件改动时，可以先审阅计划。 | [Best practices](https://code.claude.com/docs/en/best-practices) |
| 项目规则与当次任务 | 把长期有效的构建命令和项目约定写进 `CLAUDE.md`，在对话中补充本轮目标、相关文件和验收条件。 | [CLAUDE.md 与提示词](https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts) |
| Claude Code 团队技巧 | 拿到初版方案后，追问哪些测试结果或行为变化可以验证改动。可结合文中的会话管理方法。 | [Power user tips](https://support.claude.com/en/articles/14554000-claude-code-power-user-tips) |

## Claude API、教程与 Cookbook

| 主题 | 练习建议 | 官方入口 |
| --- | --- | --- |
| 模型相关的提示词建议 | 在已有提示词中补充明确要求、示例或区分内容的标签，用同一输入比较改写前后的结果。 | [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |
| 交互式提示词课程 | 按章节改写提示词，用简短输入检验写清指令、增加示例等做法的效果。 | [anthropics/prompt-eng-interactive-tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) |
| 用元提示词起草模板 | 在 Notebook 中提供任务说明和变量，生成提示词初稿，再用预先准备的样本核对输出。 | [Cookbook · Metaprompt](https://platform.claude.com/cookbook/misc-metaprompt) |
| 文本分类 | 定义各类别并给出示例，用带有人工标注的样本集比较分类结果。 | [Cookbook · Classification](https://platform.claude.com/cookbook/capabilities-classification-guide) |
| 根据材料回答并返回引用 | 将材料传给 API，循返回的引用定位原文，复核结论并比较不同文档类型的引用结构。 | [Cookbook · Citations](https://platform.claude.com/cookbook/misc-using-citations) |
| 用 JSON Schema 约束输出 | 为调用端需要的字段指定 JSON Schema，再检查如何处理字段缺失、类型不符或异常响应。 | [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) |
| 从验收条件写评估 | 分别检查正确性、输出格式和证据引用，用常规、边界和容易混淆的样本做回归测试。 | [Develop tests](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) |

运行 API 教程或 Notebook 前，可在原文核对适用入口、模型版本、依赖和账号权限。

## 原创多轮练习

以下两组练习使用自拟场景。按顺序发送三轮提示，再用表中的验收条件检查输出。

| 场景 | 第一轮 | 第二轮 | 第三轮与验收 |
| --- | --- | --- | --- |
| 在 Claude 中整理活动须知 | 「这是虚构的折页阅览角规则。每场可登记 8 人，每人 15 分钟。迟到如何处理尚未约定。请列出已知规则和待确认项。」 | 「把已知规则写成三条以内的对外须知。保留人数和时长，单独列出待确认项。」 | 「逐条对照原始规则，列出并纠正自行补充的条件。」验收时核对每场 8 人、每人 15 分钟，以及迟到规则待确认。 |
| 在 Claude Code 中修复练习函数 | 「在本地练习项目中，`format_label` 应去掉输入首尾的空格。目前输入 `"  星图  "` 会原样返回。请找到调用位置，说明如何复现，并提出小范围修改计划。」 | 「先补一条能复现问题的失败测试，再修复并运行相关测试。输入 `"星图"` 时仍应返回原值。」 | 「列出实际运行的命令、修复前后的结果，以及仍需复核的边界情况。」验收时核对代码差异和两类输入的测试结果，一类带首尾空格，一类不带。 |

通用写法和可直接复制的练习见 [Prompt 实践手册](../README.md)。
