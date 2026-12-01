# ModelScope 国内企业与研究机构的代表模型

资料核验日期为 **2026-12-01**。本页按任务收录 10 个代表权重版本。使用或再分发前，请查看对应模型卡、许可文件和适用的底模条款。练习采用自编的虚构场景。

## 文字生成与指令跟随

| 发布方 | ModelScope 模型卡 | 发布方资料 | 权重许可 | 练习与验收 |
| --- | --- | --- | --- | --- |
| 腾讯混元 | [Hunyuan-7B-Instruct](https://modelscope.cn/models/Tencent-Hunyuan/Hunyuan-7B-Instruct/summary) | [腾讯混元 7B 使用说明](https://github.com/Tencent-Hunyuan/Hunyuan-7B) | [腾讯混元社区许可](https://huggingface.co/tencent/Hunyuan-7B-Instruct/blob/main/LICENSE)，自定义条款 | 给出一段虚构展览说明，请模型写一个标题和三行摘要。核对摘要里的地点和时间是否都有原文依据。 |
| 字节跳动 Seed | [Seed-OSS-36B-Instruct](https://modelscope.cn/models/ByteDance-Seed/Seed-OSS-36B-Instruct) | [Seed 官方模型卡与推理示例](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct) | Apache-2.0 | 给出三段编号的虚构桌游规则，请模型判定一个动作并引用依据。固定输入，按官方示例调整推理预算，分别记录输出和判定是否正确。 |
| 蚂蚁 inclusionAI | [Ling-2.6-flash](https://www.modelscope.cn/models/inclusionAI/Ling-2.6-flash) | [inclusionAI 官方模型卡](https://huggingface.co/inclusionAI/Ling-2.6-flash) | MIT | 请模型从虚构工坊通知中提取 `time` 和 `room`。将通知中的地点留空，检查回答是否标明缺失。 |
| 上海人工智能实验室 | [InternLM3-8B-Instruct](https://www.modelscope.cn/models/Shanghai_AI_Laboratory/internlm3-8b-instruct/summary) | [书生·浦语官方仓库](https://github.com/InternLM/InternLM) | 发布方模型卡标注 Apache-2.0 | 给出两条自编的读书会借阅规则。先问归还日期，再用「前一条」追问例外，检查模型能否指出对应规则并说明依据。 |
| 百度 / 飞桨 | [ERNIE-4.5-21B-A3B-Thinking](https://www.modelscope.cn/models/PaddlePaddle/ERNIE-4.5-21B-A3B-Thinking) | [ERNIE 4.5 官方仓库](https://github.com/PaddlePaddle/ERNIE) | Apache-2.0 | 给出三个虚构纸模装配步骤及先后约束，请模型排列步骤并解释依据。逐条核对约束是否满足。 |
| 中国电信 TeleAI | [TeleChat2-7B](https://modelscope.cn/models/TeleAI/TeleChat2-7B) | [TeleChat2 官方仓库与工具调用说明](https://github.com/Tele-AI/TeleChat2/blob/main/README.md) | 权重条款见模型卡 | 定义一个只读的虚构纸模型查询工具，检查模型选择的函数和传入的参数是否符合定义。 |

## 视觉与文档理解

| 发布方 | ModelScope 模型卡 | 发布方资料 | 权重许可 | 练习与验收 |
| --- | --- | --- | --- | --- |
| 上海人工智能实验室 OpenGVLab | [InternVL3.5-8B](https://modelscope.cn/models/OpenGVLab/InternVL3_5-8B) | [InternVL3.5 官方模型卡](https://huggingface.co/OpenGVLab/InternVL3_5-8B) | 发布方模型卡标注 Apache-2.0 | 请模型从自制指示牌图像里提取房间编号和时段。遮挡一行后重试，检查是否遗漏可见字段，或猜填被遮挡的内容。 |
| 面壁智能 OpenBMB | [MiniCPM-V-4.6 GGUF](https://modelscope.cn/models/OpenBMB/MiniCPM-V-4.6-gguf/summary) | [该 GGUF 版的官方模型卡与运行示例](https://huggingface.co/openbmb/MiniCPM-V-4.6-gguf) | Apache-2.0，另见模型卡的使用声明 | 自制两张图，让它们只有图形颜色和数量不同。依次提问，核对每个答案是否对应当轮所问的图片。 |

## 检索与评估配套

| 发布方 | ModelScope 模型卡 | 发布方资料 | 权重许可 | 练习与验收 |
| --- | --- | --- | --- | --- |
| 北京智源人工智能研究院 BAAI | [BGE-M3](https://www.modelscope.cn/models/BAAI/bge-m3) | [BGE-M3 官方模型卡与编码示例](https://huggingface.co/BAAI/bge-m3) | MIT | 准备一份含三个段落的虚构图册，用中文和英文分别检索同一件物品。记录已知正确段落在两次检索中的名次。 |
| 昆仑万维 Skywork | [Skywork-Reward-Llama-3.1-8B-v0.2](https://modelscope.cn/models/AI-ModelScope/Skywork-Reward-Llama-3.1-8B-v0.2)（ModelScope 托管） | [Skywork 官方模型卡与打分示例](https://huggingface.co/Skywork/Skywork-Reward-Llama-3.1-8B-v0.2) | 发布方模型卡列 Skywork Community License，并注明底模为 Llama 3.1 | 为同一道虚构问题准备两个回答，其中一个有材料依据。让模型分别打分，再用人工判断核对两者的排序。 |

复跑时记下模型版本、输入格式，以及启用的推理或工具能力，便于对照结果。
