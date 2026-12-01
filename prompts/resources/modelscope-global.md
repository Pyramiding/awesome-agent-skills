# ModelScope 国际模型与 Prompt 练习

核验日期为 2026-12-01。这里按**具体权重版本**索引代表模型。ModelScope 模型卡用于定位版本，发布方模型卡用于核对输入、对话模板、推理示例和许可。表中的试题是自编练习，可用来检查自己环境里的输出。

## Apache-2.0 与 MIT

| 发布方 | 代表版本与用法 | 可以怎样试 | 权重许可 |
| --- | --- | --- | --- |
| Mistral AI | [Mistral-Small-3.1-24B-Instruct-2503](https://modelscope.cn/models/mistralai/Mistral-Small-3.1-24B-Instruct-2503) · [发布方模型卡](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503) | 文本与图片理解。用自制展签抽取标题和场次，检查可见文字是否逐项对应。 | Apache-2.0 |
| Microsoft | [phi-4](https://www.modelscope.cn/models/microsoft/phi-4) · [发布方模型卡](https://huggingface.co/microsoft/phi-4) | 文本推理。给一道带余数的分组题，要求列出组数、余数及验算等式。 | MIT |
| Allen Institute for AI | [Olmo-3-7B-Think](https://modelscope.cn/models/allenai/Olmo-3-7B-Think) · [发布方模型卡](https://huggingface.co/allenai/Olmo-3-7B-Think) | 文本推理。用可枚举的排列题核对最终答案。模型卡另有训练资料及复现入口。 | Apache-2.0。模型卡同时列出负责任使用指引。 |
| IBM | [Granite-4.1-3B](https://modelscope.cn/models/ibm-granite/granite-4.1-3b) · [发布方模型卡](https://huggingface.co/ibm-granite/granite-4.1-3b) | 文本对话与工具调用。提供一个只读的虚构目录查询工具，检查参数、工具返回和最终答复。 | Apache-2.0 |
| Hugging Face | [SmolLM2-1.7B-Instruct](https://www.modelscope.cn/models/HuggingFaceTB/SmolLM2-1.7B-Instruct/summary) · [发布方模型卡](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) | 小型文本模型。把两段自编说明改写成三条要点，逐项核对数字与事实是否保留。 | Apache-2.0 |

## 自定义条款与非商业许可

| 发布方 | 代表版本与用法 | 可以怎样试 | 权重许可与访问提示 |
| --- | --- | --- | --- |
| Meta | [Meta-Llama-3-8B-Instruct](https://www.modelscope.cn/models/LLM-Research/Meta-Llama-3-8B-Instruct/)（LLM-Research 同步）· [发布方模型卡](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct) | 文本对话。第一轮约定英语摘要格式，第二轮只改篇幅，核对约定是否延续。 | Llama 3 Community License 及使用政策。上游下载入口有访问条款。 |
| Google | [Gemma 3 4B IT](https://www.modelscope.cn/models/google/gemma-3-4b-it) · [发布方模型卡](https://huggingface.co/google/gemma-3-4b-it) | 图文理解。给一张自制图表截图，提取两个可见数值并核对单位。 | Gemma 使用条款。Hugging Face 上游入口要求登录并接受条款。 |
| NVIDIA | [Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16](https://www.modelscope.cn/models/nv-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16)（nv-community 同步）· [发布方模型卡](https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16) | 支持视频、音频、图片与文本输入。用自制短音频核对转写，先在模型卡查适用输入格式。 | NVIDIA Open Model Agreement。 |
| Cohere Labs | [Aya Expanse 8B](https://modelscope.cn/models/AI-ModelScope/aya-expanse-8b)（AI-ModelScope 同步）· [发布方模型卡](https://huggingface.co/CohereLabs/aya-expanse-8b) | 多语言文本。把虚构报名说明分别改写成中文和西班牙语，核对两版的日期、名额。 | CC BY-NC 4.0，属非商业许可，另查 Cohere Labs 使用政策。 |
| Technology Innovation Institute（TII） | [Falcon3-10B-Instruct](https://www.modelscope.cn/models/tiiuae/Falcon3-10B-Instruct) · [发布方模型卡](https://huggingface.co/tiiuae/Falcon3-10B-Instruct) | 文本生成与指令跟随。让模型用三条要点归纳一份自编规则，逐条检查出处。 | TII Falcon-LLM License 2.0。 |
| Liquid AI | [LFM2.5-2.6B](https://modelscope.cn/models/LiquidAI/LFM2.5-2.6B) · [发布方模型卡](https://huggingface.co/LiquidAI/LFM2.5-2.6B) | 文本对话与工具调用。用固定返回值模拟只读查询，分别检查工具请求和回答。 | LFM Open License v1.0（LFM1.0）。 |

下载、自托管和二次分发前，按所选版本查看模型卡、许可文件和任何访问条件。同步版本也应核对原发布方条款。实际运行时记录版本、权重格式和对话模板，再用同一份虚构输入比较输出。
