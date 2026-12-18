# 国内 AI 工具与 MCP 接入

[返回总目录](../README.md) · [桌面办公](#桌面办公与通用助手) · [编程开发](#编程助手与开发环境) · [智能体平台](#智能体与工作流平台) · [WorkBuddy 练习](#用-workbuddy-核对活动日程) · [CodeBuddy 练习](#用-workbuddy-code-核对接口)

如果要整理文件、核对日程，从 [WorkBuddy](#用-workbuddy-核对活动日程) 开始。如果要在代码里查接口、做回归检查，选 [WorkBuddy Code](#用-workbuddy-code-核对接口)。根据[腾讯更名公告](https://cloud.tencent.com/announce/detail/2609)，原 CodeBuddy 现在叫 WorkBuddy Code，旧文档和命令中仍可见原名。

本页收录 **20 款工具与平台**，按接入外部 MCP 服务的用途分组。资料核对日期为 2026-12-18。示例使用虚构或公开资料，按各家文档编写，未逐个安装客户端验证。

## 桌面办公与通用助手

| 产品与官方说明 | 在哪里接入 MCP | 使用案例 |
| --- | --- | --- |
| [腾讯 WorkBuddy](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/MCP-Guide) | 在「插件 → MCP 服务器 → 配置 MCP」中选用户级或项目级配置。 | 用[两份日程](#用-workbuddy-核对活动日程) 做一次校对，按项目名标出变更和新增项。 |
| [千问办公 QwenWork](https://docs.qwenwork.cn/features/connectors) | 桌面端打开「扩展 → 连接器 → + 添加」，可以导入 JSON 或手动填写。 | 把练习目录里的活动手册整理成一页参观指南，每条标明文件名。 |
| [QoderWork CN](https://docs.qoder.cn/qoderwork/user-guide/scalability/getting-started) | 在「设置 → 连接器与 MCP」手动添加。另一版本的 [QoderWork](https://docs.qoder.com/zh/qoderwork/connectors) 从「扩展 → 连接器」进入。 | 只读比较两份展品清单，找出编号相同但名称不同的记录。 |
| [钉钉悟空](https://wukong.dingtalk.com/docs/quick-start/general-settings/) | 左下角头像 → 设置 → MCP 服务，按类型填写连接参数。 | 读取虚构读书会纪要，分出已决定和待确认的事项，不创建待办。 |
| [TRAE 轻量版（原扣子）](https://docs.coze.cn/mcp) | 在桌面端或网页端的「扩展 → MCP」添加后绑定给 Agent。支持 Streamable HTTP 和 SSE，暂不支持 stdio。 | 接入官方文档 MCP，查找如何给 Agent 添加工具，附操作步骤和来源。 |
| [Cherry Studio](https://cherryai.com/docs/zh-cn/advanced-basic/extensions/mcp/) | 在「设置 → MCP → MCP 服务器」添加并启动服务，再绑定给需要使用它的智能体。 | 只给校对助手开放文件读取，列出样例目录里没有一级标题的 Markdown 文件。 |
| [DeepChat](https://github.com/ThinkInAIXYZ/deepchat/blob/dev/README.zh.md) | 桌面客户端支持 MCP 工具、资源和提示模板，也可回看工具调用记录。 | 用 Git 服务查看示例库最近两次提交，根据调用记录核对引用的提交号。 |

## 编程助手与开发环境

| 产品与官方说明 | 在哪里接入 MCP | 使用案例 |
| --- | --- | --- |
| [腾讯 WorkBuddy Code（原 CodeBuddy）](https://www.workbuddy.cn/docs/ide/User-guide/MCP) | IDE 5.0 及以上，从聊天框「+ → MCP → 管理 MCP」进入「我的 MCP」。独立 CLI 仍使用 `codebuddy` 命令。 | [查询 Workers 文档](#用-workbuddy-code-核对接口)，逐项对照示例函数的参数和用途。 |
| [百度文心快码 Comate](https://comate.baidu.com/docs/IDE%E5%8A%9F%E8%83%BD/MCP/) | 在 Zulu 标题栏选择「更多 → MCP」，按项目配置和启停服务。 | 用 Playwright 在本地示例页提交空表单，列出焦点位置与错误提示。 |
| [华为云码道 CodeArts](https://support.huaweicloud.com/usermanual-codeartsdesktop/desktop_0015.html) | 桌面端在「扩展 → 连接器」配置本地或远程服务。[CLI 配置](https://support.huaweicloud.com/usermanual-cli/codeartsagent_cli_0035.html)单独管理。 | 用 Git 对比练习库两个提交，区分实现、测试和文档的变化。 |
| [智谱 ZCode](https://zcode.z.ai/cn/docs/mcp-services) | 「设置 → MCP 服务器」可选用户或工作区。工作区服务先核对来源再信任，已有任务用 `/reload` 重载。 | 用 Serena 定位示例项目的同名函数，只列出指向指定定义的引用。 |
| [京东 JoyCode](https://joycode.jd.com/docs/joycode/mcp-extensions/) | 在「设置 → 扩展管理 → MCP」添加服务。[JoyCode IDE](https://joycode.jd.com/docs/scalability/MCP/) 也能把工具分配给指定智能体。 | 给评审角色接入只读 GitHub 工具，列出公开 PR 未覆盖的边界测试。 |
| [MiniMax Code](https://github.com/MiniMax-AI/minimax-code/blob/main/README.md) | 标准会话下用 `/mcp` 管理远程服务授权，按需发现工具。 | 用 Context7 检索指定版本的 SDK，核对教程里哪些参数仍然有效。 |

## 智能体与工作流平台

| 产品与官方说明 | 在哪里接入 MCP | 使用案例 |
| --- | --- | --- |
| [飞书 Aily 企业工作伙伴](https://aily.feishu.cn/hc/1u7kleqg_73ahi33a) | 在 MCP 模块选择已有服务或添加自定义端点，核对当前用户的可用范围。 | 从公开展览资料库检索三场活动，逐项附上地点、日期和来源。 |
| [阿里云百炼 Agent](https://help.aliyun.com/zh/model-studio/managed-agents-mcp) | 在智能体编辑页添加已开通的 MCP 服务。挂载时默认启用全部工具，可逐个关闭。 | 只保留文档检索，查一个公开 API，检查调用记录中是否只用了该工具。 |
| [腾讯云智能体开发平台](https://cloud.tencent.com/document/product/1759/117855) | 添加自定义 MCP 时填写在线地址和传输类型。若工具列表为空，连接成功也不会生成可用工具。 | 接入公开文档检索，核对发现的工具名和必填参数，再在工作流中试查一次。 |
| [QoderWake CN](https://docs.qoder.cn/qoderwake/skills-and-integrations) | 在「能力与资源 → 连接器」添加服务，再将连接器分配给指定 Waker。 | 让资料员检索公开文档，撰稿员仅根据整理稿生成常见问题解答，检查两个角色的工具范围。 |
| [QwenPaw](https://github.com/agentscope-ai/QwenPaw/blob/main/website/public/docs/mcp.zh.md) | 在控制台「设置 → MCP」添加客户端，可按工具和调用来源调整权限。 | 为一个练习智能体接入时区工具，换算上海和东京的观测时间。 |
| [Dify](https://dify.ai/blog/v1-6-0-built-in-two-way-mcp-support) | 在工具中接入 HTTP MCP 服务供智能体或工作流调用。把自己的应用发布为 MCP 是另一个操作。 | 在检索步骤读取公开手册，在总结步骤逐段附来源，缺失信息保留为空。 |
| [FastGPT](https://doc.fastgpt.cn/guide/build/tools/mcp_tools) | 在「工作台 → 我的工具 → 新建 → MCP 工具」填入服务地址并解析，核对工具参数后再创建。 | 让工作流从公开教程提取章节清单，记录每章的标题、链接和缺失项。 |

## 旧名称与已有条目

| 搜索词 | 当前入口 |
| --- | --- |
| CodeBuddy、腾讯云代码助手 | [WorkBuddy Code IDE](https://www.workbuddy.cn/docs/ide/User-guide/MCP) 与[独立 CLI](https://www.codebuddy.cn/docs/cli/mcp) 分别配置。办公版 [WorkBuddy](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/MCP-Guide) 另有配置入口。 |
| 通义灵码、Lingma | [阿里云更名说明](https://docs.qoder.cn/product-overview/introduction-of-qodercn)将原编码桌面应用列为 Qoder CN IDE。查看 [Qoder CN 的 MCP 设置](https://docs.qoder.cn/user-guide/guide-for-using-mcp)，对照[已有 Qoder 条目](clients.md#编辑器与桌面开发环境)。 |
| 扣子、Coze | [国内扣子品牌已升级为 TRAE 轻量版](https://docs.coze.cn/coze-brand-upgrade-for-personal)。上表介绍轻量版的智能体扩展，开发环境请看 [TRAE IDE](clients.md#编辑器与桌面开发环境)。 |

已经使用终端的读者可直接查看 [Qwen Code、Kimi Code 和 DeepSeek Harness](clients.md#终端与编码智能体) 的接入方式。这些已有工具没有重复计入本页。

## 用 WorkBuddy 核对活动日程

这个练习用[初稿](examples/stargazing/draft.md)和[修订稿](examples/stargazing/revised.md)检查活动顺序调整、场地冲突和时间首尾相接这三种情况。无需连接真实日历或消息账号。

1. 在本地打开 `mcp/examples/stargazing` 练习目录。按 [Filesystem 只读配置](quickstart.md#只读检查本地示例) 准备已安装的文件服务，将允许目录改为这个子目录。
2. 按 [WorkBuddy MCP 指南](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/MCP-Guide) 进入「插件 → MCP 服务器 → 配置 MCP」。这个练习选项目级，用户级配置会供其他项目复用。已有配置时，只把新服务合并到原有的 `mcpServers` 中。
3. 替换下面的目录占位符，再保存。先检查服务已连接，并用 `list_allowed_directories` 核对范围。只读设置只约束这个文件服务，练习时不启用其他文件或命令工具。

```json
{
  "mcpServers": {
    "schedule-demo": {
      "command": "mcp-server-filesystem",
      "args": ["--read-only", "--confine-roots", "<练习目录的绝对路径>"]
    }
  }
}
```

```text
只用 schedule-demo 读取 draft.md 和 revised.md。按活动名匹配，忽略行顺序。
先列新增、取消、时间变化、地点变化，再检查修订稿里同一场地是否有重叠。
前一场结束时刻等于后一场开始时刻时不算冲突。列出冲突双方、起止时刻和分钟数。
附上两份文件中的对应活动名。只在对话中回复，不写文件，不发消息。
```

<details>
<summary>展开核对答案</summary>

- 新增「星座问答」，没有取消的活动。「望远镜体验」从露台移到星空厅。
- 「月相拼图」提前 10 分钟开始，与「星图入门」在星图室重叠 10 分钟，区间为 14:20–14:30。
- 「观测笔记」和「星座问答」在图书角于 16:10 交接，没有冲突。调换行顺序不算活动变更。

</details>

如果习惯从连接器列表添加工具，先查看[连接器接入方式](https://open.workbuddy.cn/docs/connector)。WorkBuddy 的连接器也可能通过 CLI 和 Skill 提供能力，排查时要看实际的接入方式。

## 用 WorkBuddy Code 核对接口

这个练习沿用[已经验证过的 Cloudflare 公开文档服务](quickstart.md#查询公开文档)。查询会发往远端，只需要公开的接口名。IDE 和 CLI 选一个即可。

**IDE 5.0 及以上**　按[官方指南](https://www.workbuddy.cn/docs/ide/User-guide/MCP)打开「+ → MCP → 配置 MCP」。下面是用户级配置示例，对当前环境的所有项目生效。若已有其他服务，保留原配置，仅合并空闲名称下的新条目。

```json
{
  "mcpServers": {
    "cf-docs-demo": {
      "type": "streamableHttp",
      "url": "https://docs.mcp.cloudflare.com/mcp"
    }
  }
}
```

保存后打开「管理 MCP → 我的 MCP」，检查能否看到文档检索工具。如果已有同名服务，请先换一个新名称，并同步修改提问中的名称。

**独立 CLI**　按 [CLI 接入表](quickstart.md#接入一个客户端) 添加服务。CLI 命令使用 `--transport http`，和上面 IDE 配置中的 `streamableHttp` 写法不同。

```text
只用 cf-docs-demo 的 search_cloudflare_documentation 查询 Workers 的 fetch 处理函数。
核对示例签名 async fetch(request, env, ctx) 中三个参数的顺序和用途。
如果要在响应返回后继续执行一个短任务，应该查哪个参数的哪个方法？
给出 Cloudflare 官方链接。如果检索失败，报告具体失败步骤，不改代码。
```

核对时应能看到工具调用记录。三个参数依次对应请求、环境绑定和执行上下文，最后一问可查 [ctx.waitUntil()](https://developers.cloudflare.com/workers/runtime-apis/context/)。练习结束后，只移除本次添加的演示服务。

[比较其他客户端](clients.md) · [按任务选 MCP Server](README.md#分类目录) · [排查连接问题](quickstart.md#连接排错)
