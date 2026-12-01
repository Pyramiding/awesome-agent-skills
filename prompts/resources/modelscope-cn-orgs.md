# ModelScope 国内企业与研究机构的代表模型

核验日期 **2026-12-01**。本页按任务列举可在 ModelScope 找到的代表权重。许可标注对应表中版本，使用或再分发前查该版本的模型卡、许可文件和适用的底模条款。公开权重的发布条件因版本而异。

## 文字生成与指令跟随

| 发布方 | ModelScope 代表权重 | 原厂资料 | 许可线索 | 可以练什么 |
| --- | --- | --- | --- | --- |
| 腾讯混元 | [Hunyuan-7B-Instruct](https://modelscope.cn/models/Tencent-Hunyuan/Hunyuan-7B-Instruct/summary) | [腾讯混元 7B 使用说明](https://github.com/Tencent-Hunyuan/Hunyuan-7B) | [腾讯混元社区许可](https://huggingface.co/tencent/Hunyuan-7B-Instruct/blob/main/LICENSE)，自定义条款 | 给一段虚构小展览说明，分别要求标题和三行摘要，检查摘要有无新增地点或时间。 |
| 字节跳动 Seed | [Seed-OSS-36B-Instruct](https://modelscope.cn/models/ByteDance-Seed/Seed-OSS-36B-Instruct) | [Seed 官方模型卡与推理示例](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct) | Apache-2.0 | 给三段编号的虚构桌游规则，要求判定一个动作并引用依据。固定输入，对照原厂示例的推理预算设置，分别记录输出与判断是否正确。 |
| 蚂蚁 inclusionAI | [Ling-2.6-flash](https://www.modelscope.cn/models/inclusionAI/Ling-2.6-flash) | [inclusionAI 官方模型卡](https://huggingface.co/inclusionAI/Ling-2.6-flash) | MIT | 将虚构工坊通知整理成 `time`、`room` 两个字段。留空地点，检查输出是否表示缺失。 |
| 上海人工智能实验室 | [InternLM3-8B-Instruct](https://www.modelscope.cn/models/Shanghai_AI_Laboratory/internlm3-8b-instruct/summary) | [书生·浦语官方仓库](https://github.com/InternLM/InternLM) | 上游模型卡标注 Apache-2.0 | 给两条自造的读书会借阅规则，先问归还日期，再用「前一条」追问例外，检查多轮指代与依据。 |
| 百度 / 飞桨 | [ERNIE-4.5-21B-A3B-Thinking](https://www.modelscope.cn/models/PaddlePaddle/ERNIE-4.5-21B-A3B-Thinking) | [ERNIE 4.5 官方仓库](https://github.com/PaddlePaddle/ERNIE) | Apache-2.0 | 给虚构纸模装配的三个步骤及先后约束，要求返回顺序和依据。核对所有约束都满足。 |
| 中国电信 TeleAI | [TeleChat2-7B](https://modelscope.cn/models/TeleAI/TeleChat2-7B) | [TeleChat2 官方仓库与工具调用说明](https://github.com/Tele-AI/TeleChat2/blob/main/README.md) | 权重条款见模型卡 | 定义只读的虚构纸模型查询工具，检查模型选出的函数和参数是否符合定义。 |

## 视觉与文档理解

| 发布方 | ModelScope 代表权重 | 原厂资料 | 许可线索 | 可以练什么 |
| --- | --- | --- | --- | --- |
| 上海人工智能实验室 OpenGVLab | [InternVL3.5-8B](https://modelscope.cn/models/OpenGVLab/InternVL3_5-8B) | [InternVL3.5 原厂模型卡](https://huggingface.co/OpenGVLab/InternVL3_5-8B) | 上游模型卡标注 Apache-2.0 | 从自制场地指示牌图像提取房间编号和时段。用遮挡一行的版本再试一次，逐项核对是否少写或猜填。 |
| 面壁智能 OpenBMB | [MiniCPM-V-4.6 GGUF](https://modelscope.cn/models/OpenBMB/MiniCPM-V-4.6-gguf/summary) | [该 GGUF 版的原厂模型卡与运行示例](https://huggingface.co/openbmb/MiniCPM-V-4.6-gguf) | Apache-2.0，另见模型卡的使用声明 | 自制两张仅在图形颜色和数量上有差异的图片，依次提问，查看答案是否引用了正确图片中的细节。 |

## 检索与评估配套

| 发布方 | ModelScope 代表权重 | 原厂资料 | 许可线索 | 可以练什么 |
| --- | --- | --- | --- | --- |
| 北京智源人工智能研究院 BAAI | [BGE-M3](https://www.modelscope.cn/models/BAAI/bge-m3) | [BGE-M3 原厂模型卡与编码示例](https://huggingface.co/BAAI/bge-m3) | MIT | 建一个三段式虚构图册，用中英文分别搜索同一件物品。对照已知匹配段落，记录其在候选中的排序。 |
| 昆仑万维 Skywork | [Skywork-Reward-Llama-3.1-8B-v0.2](https://modelscope.cn/models/AI-ModelScope/Skywork-Reward-Llama-3.1-8B-v0.2)（ModelScope 托管） | [Skywork 原厂模型卡与打分示例](https://huggingface.co/Skywork/Skywork-Reward-Llama-3.1-8B-v0.2) | 原厂模型卡列 Skywork Community License，并列明基于 Llama 3.1 | 给同一条虚构问答准备一份有材料依据、一份缺乏依据的答案，跑打分，拿人工核对结果检查两者的排序。 |

表中的练习是独立编写的输入和验收建议。复跑时记录模型版本、输入格式和是否启用相应的推理或工具能力，方便对照结果。
