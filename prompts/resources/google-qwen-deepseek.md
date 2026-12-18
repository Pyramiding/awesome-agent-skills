# Gemini、千问与 DeepSeek 的官方案例

链接核验日期为 2026-12-01。可按对话产品、编程工具或 API 选择案例。复现官方示例前，请在原文核对所用账号、模型和接口的支持范围。

## Google Gemini

| 官方资源 | 入口 | 练习建议 |
| --- | --- | --- |
| [自定义 Gem 的提示词写法](https://support.google.com/gemini/answer/15235603) | Gemini Apps | 把一项常做的任务写成可保存的指令，说明目标、背景和格式，再用两种输入检查是否都满足输出要求。 |
| [Google Workspace 的 Gemini 提示词指南](https://workspace.google.com/learning/content/gemini-prompt-guide) | Workspace | 从写作、资料整理或其他办公案例中选一项任务，逐轮补充背景、受众和交付格式，比较输出。 |
| [Antigravity CLI 最佳实践](https://antigravity.google/docs/cli/best-practices) | 编程工具 | 让 Agent 阅读示例仓库，列出计划和涉及的文件。审阅计划后再实施，用代码差异和测试结果验收。 |
| [Google AI Studio 提示词设计](https://aistudio.google.com/docs/prompting-strategies) | Gemini API | 给同一项任务补充少量输入与输出示例，观察结果中的标签和格式是否更一致。 |
| [Gemini 结构化输出](https://aistudio.google.com/docs/structured-output) | Gemini API | 用 JSON Schema 声明字段和类型，为缺失值指定表示方式，再检查结果能否通过解析和校验。 |
| [Vertex AI 提示词案例库](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/prompt-gallery) | Vertex AI | 按任务找成对的输入与输出示例，涵盖分类、文档问答、摘要和代码解释等。 |
| [识别文档中的实体](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/prompt-gallery/samples/extract_document_entity_extraction) | Vertex AI 案例 | 参考示例定义要提取的字段，用自拟的单页材料练习，逐项核对返回结果与原文。 |
| [文本信息提取 Notebook](https://github.com/google-gemini/cookbook/blob/main/examples/prompting/Basic_Information_Extraction.ipynb) | 官方 GitHub 案例 | 参考 Notebook 中的上下文、示例和输出要求，从一段自然语言文本中提取指定信息。 |

Google 已在 2026-06-18 将 Gemini CLI 的个人免费及 Google AI Pro、Ultra 用户迁移到 Antigravity CLI。企业许可证和已有 API 密钥的适用情况见官方说明。 [Google 迁移公告](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)

[Antigravity 的 App、IDE 与 CLI](../../mcp/clients.md#google-antigravity) · [用 MCP 查询公开文档](../../mcp/quickstart.md#查询公开文档)

**入门练习**　自拟一张纸船展签，写明名称、材料和颜色，尺寸留空。第一轮请模型提取这四个字段，第二轮补充字段类型和缺值规则，要求尺寸缺失时返回 `null`。检查返回值能否被解析为 JSON，并核对颜色与原文一致、尺寸字段存在且值为 `null`。

## 千问与 Qwen

| 官方资源 | 入口 | 练习建议 |
| --- | --- | --- |
| [千问对话](https://www.qianwen.com/chat/) | 网页助手 | 用两轮对话整理自拟材料。第一轮生成大纲，第二轮只修改一个条目，再逐项核对修订范围。 |
| [百炼文生文 Prompt 指南](https://help.aliyun.com/zh/model-studio/prompt-engineering-guide) | 基础写法与案例 | 给一项描述笼统的任务补上受众、示例和结果格式，用同一输入比较改写前后的输出。 |
| [Qwen Code 常用工作流](https://qwenlm.github.io/qwen-code-docs/en/users/common-workflow/) | 编程工具 | 在示例项目中练习读代码、修问题或补测试。先定位入口和测试，再审阅改动方案，最后验证行为。 |
| [Qwen Code 官方案例集](https://github.com/QwenLM/qwen-code-examples) | 官方 GitHub 案例 | 浏览自定义命令、扩展或 SDK 示例，把重复的检查步骤写成可复用的任务。 |
| [千问 API 多轮对话](https://help.aliyun.com/zh/model-studio/multi-round-conversation) | 百炼 API | 用同一个含有指代的追问，对照携带前文和仅发送追问时的结果，并记录两次请求实际发送的消息。 |
| [百炼结构化输出](https://help.aliyun.com/zh/model-studio/qwen-structured-output) | 百炼 API | 分别检查 JSON 语法、必填字段和字段类型，并按文档核对所用模型、地域和接口是否支持。 |
| [Qwen-Agent 的检索问答案例](https://github.com/QwenLM/Qwen-Agent/blob/main/examples/assistant_rag.py) | 官方 GitHub 案例 | 用自拟笔记练习检索问答。准备一题可从笔记作答、一题缺少依据，分别检查引用和缺口说明。 |

**入门练习**　新建一个带测试的示例项目，函数接收蓝、黄、紫三色书签标签。第一轮请 Qwen Code 只读检查代码，说明筛选入口和现有测试。第二轮补一条「空列表返回空结果」的测试。核对改动范围和终端测试输出。

## DeepSeek

| 官方资源 | 入口 | 练习建议 |
| --- | --- | --- |
| [DeepSeek 官网的网页对话入口](https://www.deepseek.com/en/) | 网页助手 | 从官网打开 DeepSeek Web，请它为一段自拟短文写摘要。再追问摘要中的每条信息对应哪句原文。 |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) | 工作区 Agent | 查看官方项目的会话、插件和工具入口。在空白工作区先说明任务范围，运行后核对实际使用的文件和工具。 |
| [构建 Chatbot](https://api-docs.deepseek.com/zh-cn/guides/build_a_chatbot/) | DeepSeek API 案例 | 从普通对话、联网、读取链接或处理文件中选一项，核对对应模型和协议的支持范围。 |
| [多轮对话](https://api-docs.deepseek.com/zh-cn/guides/multi_round_chat/) | Chat Completions | 参考示例在客户端拼接对话历史，核对上一轮回复和下一轮请求，检查指代是否明确。 |
| [JSON Output](https://api-docs.deepseek.com/zh-cn/guides/json_mode/) | DeepSeek API | 为摘要或提取任务定义返回字段，在调用端验证 JSON 语法和字段值，并按文档处理空输出。 |
| [思考模式](https://api-docs.deepseek.com/zh-cn/guides/thinking_mode/) | DeepSeek API | 用一道自拟的约束题比较不同模式的最终答案，并按所用接口处理后续各轮的消息。 |
| [Tool Calls](https://api-docs.deepseek.com/zh-cn/guides/tool_calls/) | DeepSeek API | 参考示例实现一个只读的虚构目录查询工具，查看函数参数、工具返回值和最终答复分别出现在哪一轮。 |

**入门练习**　第一轮给出虚构桌游的三条规则和两种动作。第二轮追问「上一轮的第二种动作还可用吗？请引用规则编号」。用 Chat Completions 复现时，按官方多轮示例构造两次请求，检查模型能否根据历史消息找对动作和规则。
