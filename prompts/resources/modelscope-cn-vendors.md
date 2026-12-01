# ModelScope 国内厂商与代表模型

**核验日期 2026-12-01。** 以下是可在 ModelScope 找到权重的代表版本，覆盖通用对话、编程、推理和多模态。表中的许可针对该款模型，使用、再分发或商用前请核对原厂条款及所下载版本。练习为独立虚构输入及预期检查点。

| 厂商 | ModelScope 模型卡 | 原厂用法 | 该版本许可 | 可以怎样练 |
| --- | --- | --- | --- | --- |
| 月之暗面 Moonshot AI | [Kimi-K3.1-Pro](https://modelscope.cn/models/moonshotai/Kimi-K3.1-Pro) | [官方模型卡与推理说明](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | [Kimi K3.1-Pro License](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE)，自定义条款 | 自画一张有留空字段的展签并传图，要求只提取可见的展品名、材料和颜色。检查空缺有没有被填成猜测。 |
| 智谱 Z.ai | [GLM-5.2](https://modelscope.cn/models/ZhipuAI/GLM-5.2/summary) | [官方模型卡与部署说明](https://huggingface.co/zai-org/GLM-5.2) | MIT | 在虚构阅读清单工具里给排序函数加一条规则。先让模型说明会影响哪些行为，再请它用空输入、重复条目和相同排序键写验证用例。 |
| MiniMax | [MiniMax-M3.1-Flash](https://modelscope.cn/models/MiniMax/MiniMax-M3.1-Flash) | [官方模型卡与部署说明](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | [MiniMax Community License](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/main/LICENSE)，含商用条件 | 给一段虚构乐谱目录，要求按作品编号生成含标题和乐器的 JSON。解析输出并检查字段和值，再用查不到的编号测试缺项。 |
| 阶跃星辰 StepFun | [Step-3.5-Flash](https://modelscope.cn/models/stepfun-ai/Step-3.5-Flash) | [官方模型卡与调用示例](https://huggingface.co/stepfun-ai/Step-3.5-Flash) | Apache-2.0 | 给出三名虚构乐手的空闲时段，要求选一段共同排练时间。再换成没有交集的输入，检查是否明确报告冲突。 |
| 小米 Xiaomi MiMo | [MiMo-V2.5](https://modelscope.cn/models/XiaomiMiMo/MiMo-V2.5) | [官方模型卡与部署说明](https://huggingface.co/XiaomiMiMo/MiMo-V2.5) | MIT | 给一张自绘节奏卡，要求按顺序列出图里的符号和数量。第二轮只修改一种符号的数量，对照其余字段是否保留。 |
| 美团 LongCat | [LongCat-Flash-Chat](https://www.modelscope.cn/models/meituan-longcat/LongCat-Flash-Chat) | [官方对话模板与推理说明](https://github.com/meituan-longcat/LongCat-Flash-Chat/blob/main/README.md) | MIT | 先给两个虚构桌游角色及行动规则，第二轮追问“第二个角色还能再行动吗”。核对指代和规则来源，并按原厂对话模板保留前文。 |
| 百川智能 Baichuan | [Baichuan2-7B-Chat](https://modelscope.cn/models/baichuan-inc/Baichuan2-7B-Chat) | [原厂推理示例](https://github.com/baichuan-inc/Baichuan2/blob/main/README.md) | [Baichuan2 模型社区许可](https://www.modelscope.cn/api/v1/models/baichuan-inc/Baichuan2-7B-Chat/repo?FilePath=Community+License+for+Baichuan2+Model.pdf&Revision=master#page=1)，商用需按条款取得授权 | 用一段虚构活动说明练习短摘要，核对时间、人数和地点。继续追问一个原文未给出的细节，检查回答是否说明资料缺口。 |
| 零一万物 01.AI | [Yi-1.5-9B-Chat-16K](https://modelscope.cn/models/01ai/Yi-1.5-9B-Chat-16K) | [官方模型卡与用法](https://huggingface.co/01-ai/Yi-1.5-9B-Chat-16K) | Apache-2.0 | 给几段自拟规则，并要求按段落编号提取两条约束。交换段落顺序后重跑，比较提取结果和引用位置。 |
| 商汤 SenseNova | [SenseNova-Loop-9B](https://modelscope.cn/models/sensenova/SenseNova-Loop-9B) | [官方运行与部署说明](https://github.com/OpenSenseNova/SenseNova-Loop) | Apache-2.0 | 给一段自己编写的纸模尺寸说明，要求列出输入值、代入式和结果。用手算核对数值和单位，再试一次字段缺失的输入。 |

从某个任务开始时，记录模型 ID、具体权重版本、推理工具和对话模板。对话模型与基础模型的入参通常不同，工具调用和图像输入也取决于运行端支持。比较两个模型时，可先用相同的虚构输入与验收点，再分别按各自模型卡组装请求。 [Prompt 对照方法](../README.md#怎么比较两个版本)
