# ModelScope 开放权重模型与 Prompt 练习

资料核验日期为 **2026-12-01**。索引收录 **31 个代表权重版本**，每条附 ModelScope（魔搭）模型卡、发布方文档和一项练习。下载或运行前，请按具体版本核对访问条件、权重许可、运行环境和支持的功能。

| 索引 | 收录内容 |
| --- | --- |
| [国内模型厂商](modelscope-cn-vendors.md) | 9 个版本，包括 Kimi、GLM、MiniMax 和 StepFun |
| [国内企业与研究机构](modelscope-cn-orgs.md) | 10 个版本，覆盖通用对话、视觉理解、文本检索和评估 |
| [国际厂商与研究机构](modelscope-global.md) | 11 个版本，包括 Llama、Mistral、Phi、Gemma 和 Olmo |
| [Gemini、千问与 DeepSeek](google-qwen-deepseek.md) | 另有对话、编程工具和 API 的官方案例 |

## OpenAI 开放权重案例

| 发布方 | ModelScope 模型卡 | 发布方资料 | 权重许可 | 练习与验收 |
| --- | --- | --- | --- | --- |
| OpenAI | [openai-mirror/gpt-oss-20b](https://www.modelscope.cn/models/openai-mirror/gpt-oss-20b/summary)（平台镜像） | [gpt-oss 官方仓库](https://github.com/openai/gpt-oss) · [Harmony 对话格式](https://developers.openai.com/cookbook/articles/openai-harmony) | Apache-2.0，另见发布方的使用政策 | 在支持 Harmony 的推理环境中，让模型从虚构展签提取指定字段。检查最终回答能否解析为符合要求的 JSON。 |

ChatGPT、Codex 和 OpenAI API 的更多示例见 [OpenAI 官方案例](openai.md)。

## 选版本与运行入口

1. **按任务选模型。** 对话优先选 Chat 或 Instruct 版。图片任务先查支持的输入格式。检索任务可用 Embedding 模型对文本编码，或让 Reranker 对候选重排。
2. **核对版本与来源。** 用 ModelScope 模型卡定位权重文件和版本，再从发布方文档确认许可证、对话模板和推理用法。如果选择镜像或量化权重，记下对应的版本和来源。
3. **记录运行设置。** 记下模型 ID、revision、运行方式、量化设置、采样参数和对话模板。比较两版 Prompt 时固定模型与运行配置。比较两种模型时使用同一份用户输入，并分别按各自的官方模板组装请求。

| 工具入口 | 用途 |
| --- | --- |
| [ModelScope 模型库](https://modelscope.cn/models) · [模型下载说明](https://modelscope.cn/docs/models/download) | 查找具体权重和模型卡。下载之前核对文件大小、所需硬件和许可。 |
| [ModelScope Hub 客户端](https://github.com/modelscope/modelscope_hub) | 参考 SDK 或 CLI 示例，记录下载的确切模型版本。 |
| [Transformers 对话模板](https://huggingface.co/docs/transformers/main/en/chat_templating) | 查看不同对话模型如何把角色消息转换为模型输入。 |
| [vLLM 快速开始](https://docs.vllm.ai/en/stable/getting_started/quickstart/) | 查找 ModelScope 权重加载方式，以及离线生成和对话服务的运行示例。 |
| [EvalScope](https://github.com/modelscope/evalscope) | 把固定输入和验收标准整理成小型评估，逐项记录通过情况。 |

## 练习一 用同一输入检查对话模型

这次用一张虚构的纸模型展签测试字段提取。先发送第一条消息，收到回复后在同一对话里发送第二条。

```text
根据下面的展签输出一个 JSON 对象，键为 title、material、length_cm。
title 和 material 用字符串。length_cm 用数字，未给出时为 null。
只输出 JSON 对象。

展品名：折页小艇
材料：蓝色卡纸
```

```text
补充一项。小艇长度是 12 厘米。请输出更新后的完整 JSON，字段及其他值保持一致。
```

第一轮的预期输出是 `{"title":"折页小艇","material":"蓝色卡纸","length_cm":null}`。第二轮应只将 `length_cm` 更新为数值 `12`。两轮输出都应通过标准 JSON 解析。

还可以追加一轮测试冲突信息。告诉模型「长度记录一处写 12 厘米，另一处写 14 厘米，两者都待确认」，请它把该字段重新设为 `null`。

## 练习二 给检索模型一组带干扰项的卡片

复制下列查询和候选文本，按模型卡推荐的输入格式编码或重排。

```text
查询：纸灯罩怎样穿绳固定？

候选 A：纸灯罩卷成筒后，在顶部对边各打一个孔，再把绳子穿过两个孔系紧。
候选 B：纸灯罩用浅蓝色卡纸制作，也可以用白卡纸替换。
候选 C：折纸盒底部贴一条双面胶，以免盒子散开。
```

预期 A 排第一，因为它给出了查询所需的穿绳步骤。B 用相同的物品名称形成干扰，描述的是材料和颜色。记录所用模型、查询格式、排序和实际分数，再打乱候选顺序跑一次，检查结果是否稳定。
