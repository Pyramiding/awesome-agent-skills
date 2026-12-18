# 第一次调用 MCP Server

[返回服务清单](README.md) · [选择开发工具](clients.md) · [国内工具与平台](china.md) · [返回总目录](../README.md)

先选一个明确的验收目标。下面两个练习分别检查远程文档检索和本地文件读取，二者可以独立完成。

## 查询公开文档

示例使用 [Cloudflare Documentation MCP Server](https://github.com/cloudflare/mcp-server-cloudflare/tree/main/apps/docs-ai-search)。它提供文档检索，无需登录 Cloudflare 账号。查询文本会发给远程服务，练习只使用下面的公开问题。

### 接入一个客户端

在支持 [Streamable HTTP](https://modelcontextprotocol.io/docs/tutorials/use-remote-mcp-server) 的客户端中添加远程服务，名称可用 `cf-docs-demo`，地址为 `https://docs.mcp.cloudflare.com/mcp`。也可以从下表选一行执行。添加命令会保存配置，若已使用该名称，先换一个新名称。

| 客户端 | 添加远程服务 | 检查配置 |
| --- | --- | --- |
| [Antigravity CLI](https://antigravity.google/docs/mcp/) | `agy mcp add --type http cf-docs-demo https://docs.mcp.cloudflare.com/mcp` | `agy mcp list` |
| [Codex CLI](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) | `codex mcp add cf-docs-demo --url https://docs.mcp.cloudflare.com/mcp` | `codex mcp list` |
| [Claude Code](https://code.claude.com/docs/en/mcp) | `claude mcp add --transport http cf-docs-demo https://docs.mcp.cloudflare.com/mcp` | `claude mcp list` |
| [WorkBuddy Code CLI（原 CodeBuddy）](https://www.codebuddy.cn/docs/cli/mcp) | `codebuddy mcp add --scope user --transport http cf-docs-demo https://docs.mcp.cloudflare.com/mcp` | `codebuddy mcp list` |

WorkBuddy Code CLI 这一行写入用户级配置。使用图形界面时，查看 [WorkBuddy Code IDE 的 JSON 示例](china.md#用-workbuddy-code-核对接口)。办公版 WorkBuddy 的文件服务练习见[活动日程校对](china.md#用-workbuddy-核对活动日程)。

打开新会话，确认能看到 `search_cloudflare_documentation` 工具。若客户端给工具名加上了服务器前缀，按它显示的完整名称选择。

### 发出查询

```text
只用 cf-docs-demo 中的 search_cloudflare_documentation，查询
Cloudflare Workers fetch handler request env ctx parameters
列出 fetch 处理函数的三个参数和各自用途，并附 Cloudflare 官方页面链接。
如果工具不可用，请报告失败步骤，别凭记忆补写结果。
```

### 核对调用结果

2026-12-18 直接通过 MCP 协议验证了远程端点。以下是调用摘要，各客户端的添加命令依据各自文档整理，未逐一执行。

| 步骤 | 实际观察 |
| --- | --- |
| 初始化 | 服务名为 `docs-ai-search`，协商的协议版本为 `2025-11-25`。 |
| 发现工具 | `tools/list` 返回 `search_cloudflare_documentation`，必填参数 `query` 为字符串。 |
| 检索 | `tools/call` 返回 [Request 文档](https://developers.cloudflare.com/workers/runtime-apis/request/)等结果，内容中包含 `fetch(request, env, ctx)` 示例。 |

对照 [Fetch Handler 官方文档](https://developers.cloudflare.com/workers/runtime-apis/handlers/fetch/) 检查答案。三个参数依次表示传入的请求、运行环境的绑定和执行上下文。搜索顺序可能变化，验收时检查工具调用记录、参数顺序和来源链接。

练习结束后，可以在客户端的 MCP 设置中移除本次新增的配置。Antigravity CLI 也可以使用 `agy mcp remove cf-docs-demo`。 WorkBuddy Code CLI 的用户级示例可用 `codebuddy mcp remove cf-docs-demo --scope user` 移除。

## 只读检查本地示例

本地 [Filesystem 参考服务](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem) 通过标准输入输出（stdio）与客户端通信。这个练习需要已安装且支持下列参数的版本。先看上游安装说明，再把工作目录限制到本仓库的 [harness 示例](../harness/README.md)。

| 配置项 | 填写内容 |
| --- | --- |
| 传输方式 | `stdio` |
| 命令 | `mcp-server-filesystem`，或该程序的绝对路径 |
| 参数 | 分三项填写 `--read-only`、`--confine-roots` 和本地 `harness` 子目录的绝对路径 |

`--read-only` 只提供读取类工具，`--confine-roots` 将客户端提供的目录范围约束在指定路径内。先用 `list_allowed_directories` 检查实际范围。如果目录比预期更宽，先停下并检查配置。使用远程模型时，即使文件工具运行在本机，读到的文本也可能进入模型请求。

```text
只通过 Filesystem 读取允许目录中的 demo.py 和 test_demo.py。
不运行代码，不修改任何文件。列出 repair、repeat、publish 的默认停止原因，
各给出一条支持判断的代码或测试依据。区分推断和实际执行。
```

预期三个结果依次为 `passed`、`budget_exhausted`、`blocked`。可以在仓库根目录另行运行 `python3 -B harness/demo.py` 比较实际输出。本练习提供预期结果，未通过 Filesystem 服务实测。

## 连接排错

| 现象 | 先检查什么 |
| --- | --- |
| 工具列表里找不到服务 | 区分用户配置和项目配置，检查项目是否受信任，重新打开会话。 |
| 本地服务启动失败 | 确认可执行文件能被客户端找到、参数逐项传入，检查版本是否支持所需选项。 |
| 远程服务返回 404 或 410 | 回到上游核对端点和传输方式。Cloudflare 文档服务已采用 `/mcp`，旧的 `/sse` 已停用。 |
| 已连接但调用被拒绝 | 检查登录、工具列表、资源授权和单次审批。只授予本次任务确实需要的权限。 |
| 回答看似正确却没有证据 | 查看实际工具调用、输入和返回来源。必要时用 [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) 单独验证工具。 |

[查看 MCP 架构](https://modelcontextprotocol.io/docs/learn/architecture) · [本地服务接入说明](https://modelcontextprotocol.io/docs/tutorials/use-local-mcp-server) · [服务清单](README.md)
