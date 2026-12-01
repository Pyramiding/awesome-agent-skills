# ModelScope 国际模型与 Prompt 练习

资料核验日期为 **2026-12-01**。本页收录 11 个代表权重版本。用 ModelScope 模型卡定位权重，再从发布方资料核对输入格式、对话模板、运行示例和许可。练习采用自编的虚构场景。

## Apache-2.0 与 MIT

| 发布方 | ModelScope 模型卡 | 发布方资料 | 权重许可 | 练习与验收 |
| --- | --- | --- | --- | --- |
| Mistral AI | [Mistral-Small-3.1-24B-Instruct-2503](https://modelscope.cn/models/mistralai/Mistral-Small-3.1-24B-Instruct-2503) | [官方模型卡](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503) | Apache-2.0 | 测试图文理解。让模型从自制展签中提取标题和场次，逐项核对输出与可见文字。 |
| Microsoft | [phi-4](https://www.modelscope.cn/models/microsoft/phi-4) | [官方模型卡](https://huggingface.co/microsoft/phi-4) | MIT | 测试文本推理。给出一道带余数的分组题，请模型列出组数、余数和验算等式，再逐项核对。 |
| Allen Institute for AI | [Olmo-3-7B-Think](https://modelscope.cn/models/allenai/Olmo-3-7B-Think) | [官方模型卡、训练资料与复现入口](https://huggingface.co/allenai/Olmo-3-7B-Think) | Apache-2.0，另见模型卡的负责任使用指引 | 测试文本推理。给出一道可枚举的排列题，用枚举结果核对答案。 |
| IBM | [Granite-4.1-3B](https://modelscope.cn/models/ibm-granite/granite-4.1-3b) | [官方模型卡](https://huggingface.co/ibm-granite/granite-4.1-3b) | Apache-2.0 | 测试对话中的工具调用。提供一个只读的虚构目录查询工具，核对调用参数、工具返回值和最终答复。 |
| Hugging Face | [SmolLM2-1.7B-Instruct](https://www.modelscope.cn/models/HuggingFaceTB/SmolLM2-1.7B-Instruct/summary) | [官方模型卡](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) | Apache-2.0 | 用这个小型文本模型把两段自编说明改写成三条要点，逐项核对数字和事实是否保留。 |

## 自定义条款与非商业许可

| 发布方 | ModelScope 模型卡 | 发布方资料 | 权重许可 | 练习与验收 |
| --- | --- | --- | --- | --- |
| Meta | [Meta-Llama-3-8B-Instruct](https://www.modelscope.cn/models/LLM-Research/Meta-Llama-3-8B-Instruct/)（LLM-Research 同步） | [官方模型卡](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct) | Llama 3 Community License 及使用政策。上游下载入口有访问条款。 | 测试多轮文本对话。第一轮约定英文摘要格式，第二轮只调整篇幅，检查输出是否继续遵循约定格式。 |
| Google | [Gemma 3 4B IT](https://www.modelscope.cn/models/google/gemma-3-4b-it) | [官方模型卡](https://huggingface.co/google/gemma-3-4b-it) | Gemma 使用条款。Hugging Face 上游入口要求登录并接受条款。 | 测试图文理解。上传一张自制图表截图，请模型提取两个可见数值，核对输出的数值和单位。 |
| NVIDIA | [Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16](https://www.modelscope.cn/models/nv-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16)（nv-community 同步） | [官方模型卡](https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16) | NVIDIA Open Model Agreement | 支持视频、音频、图片和文本输入。查阅模型卡的音频输入格式，用自制短音频检查转写结果。 |
| Cohere Labs | [Aya Expanse 8B](https://modelscope.cn/models/AI-ModelScope/aya-expanse-8b)（AI-ModelScope 同步） | [官方模型卡](https://huggingface.co/CohereLabs/aya-expanse-8b) | CC BY-NC 4.0（非商业许可），另见 Cohere Labs 使用政策 | 测试多语言文本生成。把一份虚构报名说明分别改写成中文和西班牙语，核对两版的日期和名额。 |
| Technology Innovation Institute（TII） | [Falcon3-10B-Instruct](https://www.modelscope.cn/models/tiiuae/Falcon3-10B-Instruct) | [官方模型卡](https://huggingface.co/tiiuae/Falcon3-10B-Instruct) | TII Falcon-LLM License 2.0 | 测试文本生成和指令跟随。请模型将一份自编规则概括成三条要点，逐条核对原文依据。 |
| Liquid AI | [LFM2.5-2.6B](https://modelscope.cn/models/LiquidAI/LFM2.5-2.6B) | [官方模型卡](https://huggingface.co/LiquidAI/LFM2.5-2.6B) | LFM Open License v1.0（LFM1.0） | 测试对话中的工具调用。用固定返回值模拟只读查询，分别检查工具请求和最终答复。 |

下载、自托管或再分发前，请查看所选版本的模型卡、许可文件和访问条件。选择同步版本时，也要核对原发布方条款。对照测试时，记录版本、权重格式和对话模板，并给各模型同一份虚构输入。
