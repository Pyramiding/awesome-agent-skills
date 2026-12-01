# Prompt 官方案例与社区分享

这里汇总了截至 **2026-12-01** 核验的 **78 个 Prompt 资料入口**，并附 ModelScope 开放权重模型索引。每条资料都注明可以练习的任务，完整示例和运行条件见原文。

| 入口 | 内容 |
| --- | --- |
| [ChatGPT 与 Codex](openai.md) | ChatGPT 对话与研究、Codex 仓库工作流，以及 OpenAI API 示例和评估方法。 |
| [Claude 与 Claude Code](claude.md) | Claude 对话、Claude Code、API 示例和官方 Cookbook。 |
| [Gemini、千问与 DeepSeek](google-qwen-deepseek.md) | 三个平台各自的官方提示词指南、API 文档和案例。 |
| [ModelScope 开放权重模型](modelscope.md) | 31 个国内外模型的代表权重版本，附原厂用法、许可和对照练习。 |
| [GitHub 与其他平台](community.md) | 公开提示词库、课程、开发者案例和评估工具。 |

## 按任务找练习

| 任务 | 起步练习 |
| --- | --- |
| 通过对话完成代码变更 | 从 [Codex 与 Claude 多轮对话](../workflows.md) 开始，再查对应平台的项目规则与验证方法。 |
| 让回答给出出处 | 完成 [带来源的问答](../data-and-llm.md#带来源的问答)，再换一组公开资料，核对引用和缺失信息。 |
| 把模型输出接入程序 | 查目标平台的 JSON 输出或工具调用文档，再用 [字段提取练习](../data-and-llm.md#提取结构化字段) 核对字段及类型。 |
| 对照不同的开放权重模型 | 从 [ModelScope 索引](modelscope.md) 挑选同类模型，用同一份输入和验收点比较。 |
| 比较两版 Prompt | 按 [对照步骤](../README.md#怎么比较两个版本) 操作，可以从 [社区案例](community.md) 选一个可复现的示例。 |
| 学习某个领域的用法 | 按主题查找社区课程或公开案例，照原文用一小份输入跑通流程。 |

首次练习时，记录模型或工具的版本、输入、输出和验收结果。需要把重复的工作整理成固定流程时，可从仓库首页查找相应的 Skill。 [Skill 清单](../../README.md#目录)
