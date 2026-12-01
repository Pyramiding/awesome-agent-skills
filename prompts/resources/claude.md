# Claude 官方 Prompt 资源

核验于 2026-12-01。以下入口均由 Anthropic 发布。Claude 对话适合练习追问和修订，Claude Code 在项目中执行任务，API 案例则提供可嵌入程序的请求、响应和评估示例。

## Claude 对话与应用

| 资源 | 可以练习的任务 | 官方入口 |
| --- | --- | --- |
| Prompt 设计入门 | 给任务补上背景、读者和交付物，适合作为第一轮练习。 | [Claude 帮助中心](https://support.claude.com/en/articles/7996853-introduction-to-prompt-design) |
| 数种提示词改写示例 | 对照拆步骤、给范例和明确约束等做法。改写一项要求，再比较输出。 | [Anthropic 提示词实践文章](https://claude.com/resources/articles/best-practices-for-prompt-engineering) |
| Projects | 把反复使用的参考资料和项目指令放到项目里。新开一轮任务时，说明本轮范围及应该使用的资料。 | [经典 Projects 帮助](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) |
| 用原始数据复核统计 | 从公开报告提取待核对的数值，用原始数据重算，把原报告、重算结果与差异并列。 | [Claude Academy 案例](https://academy.claude.com/use-cases/verify-statistics-from-raw-data) |
| 自定义 Artifacts | 描述交互工具的用途和输入，拿到初版后再针对一个状态或交互提出修改。 | [Claude Academy 教程](https://academy.claude.com/tutorials/build-custom-artifacts-with-claude) |

## Claude Code

| 资源 | 可以练习的任务 | 官方入口 |
| --- | --- | --- |
| 常见工作流 | 让 Claude Code 定位代码、复现缺陷或补测试，再对照相应工作流检查结果。 | [Common workflows](https://code.claude.com/docs/en/common-workflows) |
| 给任务设验证方法 | 在要求里提供可运行的测试、可复现的操作或期望输出。涉及多文件的变更，可以先确认计划。 | [Best practices](https://code.claude.com/docs/en/best-practices) |
| 项目规则与本轮上下文 | 把长期有效的构建命令和项目约定写进 `CLAUDE.md`，在对话中补充这次的目标、相关文件和验收点。 | [CLAUDE.md 与提示词](https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts) |
| Claude Code 团队技巧 | 给初版方案补一轮验证要求，要求用行为对照或测试结果说明改动为何成立。可结合文中的会话管理技巧。 | [Power user tips](https://support.claude.com/en/articles/14554000-claude-code-power-user-tips) |

## Claude API、教程与 Cookbook

| 资源 | 可以练习的任务 | 官方入口 |
| --- | --- | --- |
| 模型相关的提示词建议 | 在已有 Prompt 中增补明确要求、示例或分区标签，再用同一输入比较结果。 | [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |
| 交互式提示词课程 | 按章节做提示词改写练习，用小输入观察直接说明、增加示例等改法的效果。 | [anthropics/prompt-eng-interactive-tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) |
| 用元提示词起草模板 | 把任务描述和变量交给 Notebook 生成初稿，再用准备好的样本核对结果。 | [Cookbook · Metaprompt](https://platform.claude.com/cookbook/misc-metaprompt) |
| 文本分类 | 给分类器标签定义与样例，用有人工标签的问题集比较不同做法。 | [Cookbook · Classification](https://platform.claude.com/cookbook/capabilities-classification-guide) |
| 根据材料回答并返回引用 | 将材料传给 API，检查回答中的结论能否定位到相应的原文位置。比较不同文档类型返回的引用结构。 | [Cookbook · Citations](https://platform.claude.com/cookbook/misc-using-citations) |
| 用 Schema 约束输出 | 为程序需要的字段指定 JSON Schema，再检查字段缺失、类型不符或异常响应的处理。 | [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) |
| 从成功标准写评估 | 把正确性、格式与是否使用证据等要求拆成单独的检查，用正常、边界和容易混淆的样本做回归。 | [Develop tests](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) |

API 教程和 Notebook 的运行条件写在各原文。准备复跑时，先检查所用产品形态、模型版本、依赖和账号权限。

## 原创多轮练习

以下是从零编写的虚构输入和预期验收。可以在对话中依次发出三轮提示，再对照输出。

| 场景 | 第一轮 | 第二轮 | 第三轮与验收 |
| --- | --- | --- | --- |
| Claude 对话，整理活动须知 | 「这是虚构的折页阅览角规则。每场可登记 8 人，每人 15 分钟，迟到如何处理尚未约定。先列出已知规则与待确认项。」 | 「把已知规则写成三条以内的对外须知。保留人数和时长，另列待确认项。」 | 「逐条回查原始规则，把自行补出的条件列出来并改正。」验收时核对 8 人、15 分钟和迟到待确认三项。 |
| Claude Code，修复一个本地练习函数 | 「在本地练习项目里，`format_label` 应清除输入首尾空格。现在 `"  星图  "` 原样返回。先找调用位置，给出复现和小范围修改计划。」 | 「按计划补一个失败测试并修复。有效输入 `"星图"` 的输出应保持原样。运行相关测试。」 | 「列出实际运行的命令、修复前的失败行为与通过后的输出，再指出需要读者自己复核的边界。」验收时查看包含带空格和无空格输入的测试证据与文件差异。 |

适合直接复制的通用写法和独立小练习见 [Prompt 实践手册](../README.md)。
