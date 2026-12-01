# ModelScope 国内厂商与代表模型

资料核验日期为 **2026-12-01**。本页收录 9 个代表权重版本，覆盖通用对话、编程、推理和多模态。许可对应表中所列版本，使用、再分发或商用前请核对发布方条款及下载版本。练习采用自编的虚构场景。

| 发布方 | ModelScope 模型卡 | 发布方资料 | 权重许可 | 练习与验收 |
| --- | --- | --- | --- | --- |
| 月之暗面 Moonshot AI | [Kimi-K3.1-Pro](https://modelscope.cn/models/moonshotai/Kimi-K3.1-Pro) | [官方模型卡与推理说明](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) | [Kimi K3.1-Pro License](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE)，自定义条款 | 上传一张自制展签，留空其中一个字段。请模型提取可见的展品名、材料和颜色，检查留空字段是否被误填。 |
| 智谱 Z.ai | [GLM-5.2](https://modelscope.cn/models/ZhipuAI/GLM-5.2/summary) | [官方模型卡与部署说明](https://huggingface.co/zai-org/GLM-5.2) | MIT | 给虚构的阅读清单工具添加一条排序规则。先让模型说明哪些行为会受影响，再请它为输入为空、条目重复和排序键相同三种情况编写测试。 |
| MiniMax | [MiniMax-M3.1-Flash](https://modelscope.cn/models/MiniMax/MiniMax-M3.1-Flash) | [官方模型卡与部署说明](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) | [MiniMax Community License](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/main/LICENSE)，含商用条件 | 给出一份虚构乐谱目录，按作品编号查询标题和乐器，要求以 JSON 返回。解析输出并核对字段和值，再用不存在的编号检查缺项处理。 |
| 阶跃星辰 StepFun | [Step-3.5-Flash](https://modelscope.cn/models/stepfun-ai/Step-3.5-Flash) | [官方模型卡与调用示例](https://huggingface.co/stepfun-ai/Step-3.5-Flash) | Apache-2.0 | 给出三名虚构乐手的空闲时段，要求选一段共同排练时间。再换成没有交集的输入，检查是否明确报告冲突。 |
| 小米 Xiaomi MiMo | [MiMo-V2.5](https://modelscope.cn/models/XiaomiMiMo/MiMo-V2.5) | [官方模型卡与部署说明](https://huggingface.co/XiaomiMiMo/MiMo-V2.5) | MIT | 上传一张自绘节奏卡，请模型按顺序列出符号和数量。第二轮只修改一种符号的数量，检查其余字段是否保留。 |
| 美团 LongCat | [LongCat-Flash-Chat](https://www.modelscope.cn/models/meituan-longcat/LongCat-Flash-Chat) | [官方对话模板与推理说明](https://github.com/meituan-longcat/LongCat-Flash-Chat/blob/main/README.md) | MIT | 先给出两个虚构桌游角色及行动规则，再按官方对话模板保留前文，追问「第二个角色还能再行动吗」。核对模型指的是哪个角色，以及引用了哪条规则。 |
| 百川智能 Baichuan | [Baichuan2-7B-Chat](https://modelscope.cn/models/baichuan-inc/Baichuan2-7B-Chat) | [官方推理示例](https://github.com/baichuan-inc/Baichuan2/blob/main/README.md) | [Baichuan2 模型社区许可](https://www.modelscope.cn/api/v1/models/baichuan-inc/Baichuan2-7B-Chat/repo?FilePath=Community+License+for+Baichuan2+Model.pdf&Revision=master#page=1)，商用需按条款取得授权 | 让模型简述一段虚构活动说明，核对时间、人数和地点。再追问一个原文未给出的细节，检查模型是否说明缺少相关信息。 |
| 零一万物 01.AI | [Yi-1.5-9B-Chat-16K](https://modelscope.cn/models/01ai/Yi-1.5-9B-Chat-16K) | [官方模型卡与用法](https://huggingface.co/01-ai/Yi-1.5-9B-Chat-16K) | Apache-2.0 | 给出几段编号规则，请模型提取两条约束并标明段落编号。交换段落顺序后重试，核对约束内容和引用位置。 |
| 商汤 SenseNova | [SenseNova-Loop-9B](https://modelscope.cn/models/sensenova/SenseNova-Loop-9B) | [官方运行与部署说明](https://github.com/OpenSenseNova/SenseNova-Loop) | Apache-2.0 | 给出一段自编的纸模尺寸说明，请模型列出输入值、代入式和结果。手算核对数值和单位，再用缺少一项输入的版本重试。 |

运行前，记下模型 ID、权重版本、推理工具和对话模板。对话模型和基础模型的输入格式通常不同，工具调用和图像输入还取决于推理环境。比较两个模型时，使用同一份虚构输入和同一套验收标准，并按各自模型卡组装请求。 [Prompt 对照方法](../README.md#怎么比较两个版本)
