# Google Antigravity 与 AI 编程工具

[返回总目录](../README.md) · [70 个 MCP Server](README.md) · [接入与排错](quickstart.md)

想让 AI 操作项目，先按工作习惯选宿主工具，再为它接入需要的 MCP Server。本页按产品整理 **15 个支持 MCP 的开发工具**，同一产品的桌面应用、编辑器和命令行合并计算。资料核对日期为 2026-12-18。

[国内 AI 工具专题](china.md)另收录 **20 款**办公助手、编程工具和智能体平台。两页合计 **35 款**。可从 [WorkBuddy](china.md#用-workbuddy-核对活动日程) 或 [WorkBuddy Code（原 CodeBuddy）](china.md#用-workbuddy-code-核对接口) 的配置练习开始。

## Google Antigravity

以「用官方资料核对示例代码，再去浏览器验证」为例。[Antigravity](https://antigravity.google/docs/mcp/) 可以同时接入文档检索与浏览器工具。先用文档服务完成第一轮，确认来源后再为本地测试页启用浏览器工具。

| 使用入口 | 在哪里添加或检查服务 | 适合的任务 |
| --- | --- | --- |
| Antigravity App | 在侧栏打开 Customizations → Installed → MCP Servers，使用 Add MCP Server，或检查已安装服务。 | 分开安排资料检索和结果复查，核对两份结论引用的页面。 |
| Antigravity IDE | 在智能体侧栏顶部打开「…」→ MCP Servers，通过 MCP Store 选择服务。 | 边读源码边查组件文档，再用 Playwright 查看测试页的键盘焦点。 |
| [Antigravity CLI](https://antigravity.google/docs/cli/mcp/) | 在会话里用 `/mcp`，或在终端运行 `agy mcp list`。支持本地 stdio 和远程 Streamable HTTP。 | 在终端接入一个文档服务，复现[同一条公开查询](quickstart.md#查询公开文档)。 |

**试一段分轮对话**

```text
第一轮只用 Context7。查 Next.js 15 中 cookies() 的调用方式，
标明实际找到的版本和来源。如果找不到对应版本，先说明缺口。
```

```text
第二轮只读我准备的本地演示项目。把代码中的调用位置与第一轮的文档对照，
列出需要核实的差异。不要改文件。再用 Playwright 打开已启动的测试页面，
报告页面上能直接观察到的现象，并单独列出无法由页面行为证实的推断。
```

如果参考旧教程，请先查 [Google 迁移公告](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/) 和 [Gemini CLI 当前说明](https://github.com/google-gemini/gemini-cli)。个人免费及 Google AI Pro、Ultra 入口已迁往 Antigravity CLI，其他授权按各自说明处理。[Antigravity Python SDK](https://github.com/google-antigravity/antigravity-sdk-python) 单独提供源码。

## 编辑器与桌面开发环境

| 工具与官方说明 | 接入特点 | 可直接试的任务 |
| --- | --- | --- |
| [Grok Build](https://docs.grok.com/build/agents-window/mcp)（[原 Cursor](https://grok.com/news/cursor-is-now-grok-build)） | 在 Agents Window 管理工具，支持 MCP Apps 交互界面。 | 用 GitHub 读取公开 Issue，再用 Excalidraw 画出涉及的模块关系。 |
| [Devin Desktop](https://docs.devin.ai/desktop/devin-local/customizations)（[原 Windsurf 桌面端](https://devin.ai/desktop)） | 为 Devin Local 按项目或用户范围配置服务。 | 从测试项目取一条待办，生成验证清单，保留状态不变。 |
| [VS Code 与 GitHub Copilot](https://code.visualstudio.com/docs/agent-customization/mcp-servers) | 用命令面板的 `MCP: Add Server` 按向导接入。 | 用 Chrome DevTools 分析本地页面，再回到编辑器定位最早的报错。 |
| [Kiro](https://kiro.dev/docs/mcp/) | 在 IDE 中配置外部检索、服务和工具。 | 对照 Terraform Registry 中的模块文档，检查规格草案是否漏了必填参数。 |
| [TRAE](https://docs.trae.cn/ide_add-mcp-servers) | 这里介绍 IDE，另见[轻量版（原扣子）](china.md#桌面办公与通用助手)。可从内置 MCP 市场添加，也能手动配置。 | 在本地测试环境用 Playwright 输入空值，核对表单提示与按钮状态。 |
| [Qoder](https://docs.qoder.com/user-guide/chat/model-context-protocol) | 给编程助手接入外部工具或远程文档服务。国内版另见 [Qoder CN IDE（原通义灵码）](https://docs.qoder.cn/user-guide/guide-for-using-mcp)。 | 查询一个公开 SDK 的版本文档，列出示例项目中需要复核的旧用法。 |
| [Zed](https://zed.dev/docs/ai/mcp) · [源码](https://github.com/zed-industries/zed) | 在 Agent Panel 中使用 MCP 工具并配置操作权限。 | 只开放读文件和检索工具，列出练习项目里含测试断言的文件。 |
| [Cline](https://docs.cline.bot/mcp/mcp-overview) · [源码](https://github.com/cline/cline) | 在开发会话里把本地项目与 MCP 工具结合。 | 读取演示页的控制台异常，给出复现过程和最小测试建议。 |

## 终端与编码智能体

| 工具与官方说明 | 接入特点 | 可直接试的任务 |
| --- | --- | --- |
| [Codex CLI](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) · [源码](https://github.com/openai/codex) | 用 `codex mcp list` 检查服务，按需用 `enabled_tools` 限定工具。 | 限定 GitHub 读取工具，归纳公开 PR 的修改和缺失的回归测试。 |
| [Claude Code](https://code.claude.com/docs/en/mcp) | 按使用范围配置服务，在会话里用 `/mcp` 核对连接。 | 从公开 Issue 提取最小复现步骤，再用本地 Git 历史查找相关变更。 |
| [OpenCode](https://opencode.ai/docs/mcp-servers/) · [源码](https://github.com/anomalyco/opencode) | 组合本地进程和远程服务，逐项控制连接。 | 对照练习仓库的 README 和在线版本文档，列出过期的参数名。 |
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/zh/users/features/mcp/) · [源码](https://github.com/QwenLM/qwen-code) | 可用 `includeTools` 与 `excludeTools` 缩小工具范围。 | 只开放检索工具，从公开教程中找出两个处理空输入的示例。 |
| [Kimi Code](https://moonshotai.github.io/kimi-code/zh/customization/mcp) · [源码](https://github.com/MoonshotAI/kimi-code) | 用 `/mcp-config` 管理配置，`/mcp` 检查状态，工具可按需加载。 | 从 Zotero 示例文献库提取同一主题的论文年份与 DOI。 |
| [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/mcp.md) | 在指定插件作用域中添加 MCP 客户端。 | 分别检查资料检索与代码审阅两个角色实际能看到哪些工具。 |

上表的源码链接指向对应项目。插件、模型服务、托管版本和关联 SDK 的许可与可用范围须分别核对。

[选择服务端](README.md#分类目录) · [试一次文档查询](quickstart.md) · [了解 Harness 如何控制执行](../harness/README.md)
