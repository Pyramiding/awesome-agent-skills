# Gemini、千问与 DeepSeek 的官方案例

链接核验日期为 2026-12-01。表格区分面向用户的对话产品、操作本地工作区的编程工具和面向开发者的 API。运行原版案例前，按对应文档查所选模型、接口和账号的能力范围。

## Google Gemini

| 官方资源 | 入口 | 可以练什么 |
| --- | --- | --- |
| [自定义 Gem 的提示词写法](https://support.google.com/gemini/answer/15235603) | Gemini Apps | 把每天重复的任务写成可保存的指令。先设目标、背景和格式，再用两种输入检查是否都遵守输出要求。 |
| [Google Workspace 的 Gemini 提示词指南](https://workspace.google.com/learning/content/gemini-prompt-guide) | Workspace | 按角色浏览写作、组织资料和办公案例。挑同一个任务，依次补充背景、受众和交付格式，比较结果。 |
| [Antigravity CLI 最佳实践](https://antigravity.google/docs/cli/best-practices) | 编程工具 | 先让 Agent 阅读玩具仓库并列出实现计划及受影响的文件，审阅后再实施，最后对照差异和测试结果。 |
| [Google AI Studio 提示词设计](https://aistudio.google.com/docs/prompting-strategies) | Gemini API | 对照指令、上下文、少样本示例等写法。给同一组文字增加示范输入输出，观察标签和格式是否更一致。 |
| [Gemini 结构化输出](https://aistudio.google.com/docs/structured-output) | Gemini API | 用 JSON Schema 声明字段和类型。为缺值设计可解析的表示，并用解析器验证结果。 |
| [Vertex AI 提示词案例库](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/prompt-gallery) | Vertex AI | 按任务找成对的输入输出示例，例如分类、文档问答、摘要和代码解释。 |
| [识别文档中的实体](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/prompt-gallery/samples/extract_document_entity_extraction) | Vertex AI 案例 | 看原例怎样列出待提取字段；用自己编写的单页材料，逐项对照原文和返回结果。 |
| [文本信息提取 Notebook](https://github.com/google-gemini/cookbook/blob/main/examples/prompting/Basic_Information_Extraction.ipynb) | 官方 GitHub 案例 | 从自由文本提取指定信息，检查原 Notebook 的上下文、示例和输出要求。 |

Google 已在 2026-06-18 将 Gemini CLI 的个人免费及 Google AI Pro、Ultra 用户迁移到 Antigravity CLI。企业许可证和已有 API 密钥的适用情况见官方说明。 [Google 迁移公告](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)

**入门练习**　虚构一张纸船展签，写明名称、材料和颜色，留空尺寸。第一轮要求抽取这四个字段，第二轮指定类型并约定尺寸缺失时返回 `null`。核对颜色保持原文、尺寸字段仍存在，最后解析 JSON。

## 千问与 Qwen

| 官方资源 | 入口 | 可以练什么 |
| --- | --- | --- |
| [千问对话](https://www.qianwen.com/chat/) | 网页助手 | 连续两轮整理自拟材料。第一轮生成大纲，第二轮只调整一个段落的写法，逐项检查其他内容。 |
| [百炼文生文 Prompt 指南](https://help.aliyun.com/zh/model-studio/prompt-engineering-guide) | 基础写法与案例 | 对照模糊需求和明确指令。练习在同一输入上补齐受众、示例和结果格式。 |
| [Qwen Code 常用工作流](https://qwenlm.github.io/qwen-code-docs/en/users/common-workflow/) | 编程工具 | 看官方如何拆解理解代码、修复问题或补测试。用玩具项目试一轮“找入口和测试 → 确认改动 → 验证行为”。 |
| [Qwen Code 官方案例集](https://github.com/QwenLM/qwen-code-examples) | 官方 GitHub 案例 | 按功能找自定义命令、扩展或 SDK 示例，再把重复的检查步骤写成可复用任务。 |
| [千问 API 多轮对话](https://help.aliyun.com/zh/model-studio/multi-round-conversation) | 百炼 API | 用同一条指代性追问，比较请求携带前文时的结果。记录每一轮实际发送的消息。 |
| [百炼结构化输出](https://help.aliyun.com/zh/model-studio/qwen-structured-output) | 百炼 API | 区分合法 JSON 与符合指定字段和类型的 JSON。分别检查语法解析和字段约束，并按文档确认模型、地域和接口支持。 |
| [Qwen-Agent 的检索问答案例](https://github.com/QwenLM/Qwen-Agent/blob/main/examples/assistant_rag.py) | 官方 GitHub 案例 | 用自编笔记练习检索后回答。准备一题有材料、一题缺材料，分别检查引用和缺口说明。 |

**入门练习**　新建一个玩具项目，函数接收蓝、黄、紫三色的书签标签。先请 Qwen Code 只读说明筛选入口和现有测试，再让它补一条“空列表时返回空结果”的测试。对照变更范围和终端测试输出。

## DeepSeek

| 官方资源 | 入口 | 可以练什么 |
| --- | --- | --- |
| [DeepSeek 官网的网页对话入口](https://www.deepseek.com/en/) | 网页助手 | 进入官网导航中的 DeepSeek Web。提交一段原创短文先取摘要，再追问摘要中各条信息对应哪句原文。 |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 工作区 Agent | 查看官方项目的会话、插件和工具入口。用自己的空白工作区练习先说明任务范围，再核对使用了哪些文件和工具。 |
| [构建 Chatbot](https://api-docs.deepseek.com/zh-cn/guides/build_a_chatbot/) | DeepSeek API 案例 | 按项目需要选择普通对话、联网、读取链接或文件处理场景，查对应模型和协议支持。 |
| [多轮对话](https://api-docs.deepseek.com/zh-cn/guides/multi_round_chat/) | Chat Completions | 官方示例演示由客户端拼接对话历史。记录模型上一轮回复和下一轮输入，检查指代对象是否明确。 |
| [JSON Output](https://api-docs.deepseek.com/zh-cn/guides/json_mode/) | DeepSeek API | 为摘要或抽取定义返回字段，在调用端检查返回内容、JSON 语法和字段值；按文档处理空输出等情况。 |
| [思考模式](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode/) | DeepSeek API | 比较同一个自拟约束题在不同模式下的最终答案，并按所用接口处理后续轮次的消息。 |
| [Tool Calls](https://api-docs.deepseek.com/zh-cn/guides/tool_calls/) | DeepSeek API | 对照官方示例看函数参数、工具响应和最终答复各出现在哪一轮。先实现一个只读的虚构目录查询工具，再检查参数和返回值。 |

**入门练习**　第一轮给出虚构桌游的三条规则和两种动作。第二轮只写“上一轮第二种动作还可用吗”，让模型引用规则编号。若用 Chat Completions 复现，按官方多轮示例构造两次请求，对照保留历史时的指代是否正确。
