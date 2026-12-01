# ModelScope 开放权重模型与 Prompt 练习

核验于 **2026-12-01**。收录 **31 个代表权重版本**，每条提供 ModelScope（魔搭）模型卡、原厂或研究团队文档及练习建议。下载条件、使用许可、推理环境和可用功能以所列版本的模型卡与 LICENSE 为准。

| 从这里看 | 覆盖方向 |
| --- | --- |
| [国内模型厂商](modelscope-cn-vendors.md) | Kimi、GLM、MiniMax、StepFun 等 9 个版本 |
| [国内企业与研究机构](modelscope-cn-orgs.md) | 通用对话、视觉语言、文本检索与评估等 10 个版本 |
| [国际厂商与研究机构](modelscope-global.md) | Llama、Mistral、Phi、Gemma、OLMo 等 11 个版本 |
| [已有平台的案例](google-qwen-deepseek.md) | Gemini、千问、DeepSeek 的对话、编程工具和 API 官方案例 |

## OpenAI 开放权重案例

| 模型 | ModelScope | 上游文档 | 可以练什么 |
| --- | --- | --- | --- |
| OpenAI gpt-oss-20b | [openai-mirror/gpt-oss-20b](https://www.modelscope.cn/models/openai-mirror/gpt-oss-20b/summary)，平台镜像 | [gpt-oss 官方仓库](https://github.com/openai/gpt-oss) · [Harmony 对话格式](https://developers.openai.com/cookbook/articles/openai-harmony) | 让模型按字段输出一张虚构展签。使用支持 Harmony 的推理入口，检查最终回答能否解析为所需 JSON。该权重标为 Apache-2.0，配套使用政策见上游。 |

ChatGPT、Codex 和 OpenAI API 的更多示例见 [OpenAI 官方案例](openai.md)。

## 选版本与运行入口

1. **按任务选模型。** 对话练习优先用 Chat 或 Instruct 版，图片任务看模型卡支持的输入格式，检索任务按上游写法使用 Embedding 或 Reranker。
2. **核对两处来源。** 从 ModelScope 模型卡看权重、文件和版本，再到原厂文档确认该版本的许可证、聊天模板与推理示例。镜像与量化转换记录各自的版本和来源。
3. **固定复跑设置。** 记下模型 ID、revision、运行方式、量化设置、采样参数和聊天模板。比较两版 Prompt 时固定模型与运行配置，比较两种模型时给它们同样的用户输入，并使用各自官方模板。

| 工具入口 | 用途 |
| --- | --- |
| [ModelScope 模型库](https://modelscope.cn/models) · [模型下载说明](https://modelscope.cn/docs/models/download) | 查找具体权重和模型卡。下载之前核对文件大小、所需硬件和许可。 |
| [ModelScope Hub 客户端](https://github.com/modelscope/modelscope_hub) | 参考 SDK 或 CLI 示例，记录下载的确切模型版本。 |
| [Transformers 对话模板](https://huggingface.co/docs/transformers/main/en/chat_templating) | 查看不同对话模型如何把角色消息转换为模型输入。 |
| [vLLM 快速开始](https://docs.vllm.ai/en/stable/getting_started/quickstart/) | 核对 ModelScope 权重入口及离线生成、对话服务的使用差异。 |
| [EvalScope](https://github.com/modelscope/evalscope) | 把重复输入和验收点加进小型对照评估，记录每项是否通过。 |

## 练习一 用同一输入检查对话模型

输入是一张虚构的纸模型展签。先复制第一轮消息，拿到输出后再发第二轮。

```text
根据下面的展签输出一个 JSON 对象，键为 title、material、length_cm。
title 和 material 用字符串；length_cm 用数字，未给出时为 null。
只输出 JSON 对象。

展品名：折页小艇
材料：蓝色卡纸
```

```text
补充一项。小艇长度是 12 厘米。请输出更新后的完整 JSON，字段及其他值保持一致。
```

**验收。** 第一轮预期是 `{"title":"折页小艇","material":"蓝色卡纸","length_cm":null}`，第二轮仅将 `length_cm` 更新为数值 `12`。两轮都应能被标准 JSON 解析器读取。想检验模型处理信息冲突的方式，可以用第三轮说明「长度记录一处写 12 厘米，另一处写 14 厘米，两者都待确认」，并要求把该字段重新设为 `null`。

## 练习二 给检索模型一组带干扰项的卡片

复制下列查询和候选文本。用模型卡推荐的查询格式编码或重排，再检查排序。

```text
查询：纸灯罩怎样穿绳固定？

候选 A：纸灯罩卷成筒后，在顶部对边各打一个孔，再把绳子穿过两个孔系紧。
候选 B：纸灯罩用浅蓝色卡纸制作，也可以用白卡纸替换。
候选 C：折纸盒底部贴一条双面胶，以免盒子散开。
```

**验收。** A 应排第一，因为它提供了查询要求的穿绳步骤。B 含相同物品名称，但只描述材料与颜色。记录所用模型、查询格式、排序和实际数值，可以再调整候选顺序跑一次。以上是验收预期。
