# 热门 MCP Server 清单

[返回总目录](../README.md) · [编程工具](clients.md) · [国内 AI 工具与平台](china.md) · [第一次调用与排错](quickstart.md)

共 **70 个 MCP Server**，按任务分为 **15 类**，来自 **66 个 GitHub 仓库**。不知道从哪开始，可以先用 [Cloudflare Docs](quickstart.md#查询公开文档) 做一次无需登录的文档查询。

[模型上下文协议（MCP）](https://modelcontextprotocol.io/docs/learn/architecture)让办公助手、开发工具和智能体平台与外部服务交换信息。以查文档为例，Antigravity 是宿主，它的 MCP 客户端连接服务端，服务端提供检索工具。Skill 可以规定查哪些资料、如何核实，Harness 负责控制执行和验收。

## 按任务快速选择

| 任务 | 建议组合 | 怎样判断完成 |
| --- | --- | --- |
| 接手陌生代码库 | [Serena 与 Codebase Memory](#代码理解与开发文档) → [Git](#文件与本地工作区) | 找到入口、调用位置，并能引用改变该行为的提交。 |
| 找出网页卡顿原因 | [Playwright 与 Chrome DevTools](#浏览器与移动端测试) | 先稳定复现，再用性能记录解释慢在哪一步。 |
| 整理论文证据 | [arXiv 与 Zotero](#论文检索与-ai-实验) → [MarkItDown](#文档处理与办公协作) | 每条结论都能回到论文、具体小节和版本。 |
| 从数据生成图表 | [DuckDB](#数据库与查询分析) → [AntV Chart](#界面设计与图表绘制) | 用虚构数据核对聚合值、横轴顺序和单位。 |
| 复查服务故障 | [Grafana、Sentry 与 Kubernetes](#云平台与故障排查) | 用同一时间窗口比对指标、异常与事件，把观察和推测分开。 |

## 分类目录

- [文件与本地工作区](#文件与本地工作区)（4） · [代码理解与开发文档](#代码理解与开发文档)（5） · [代码托管与持续集成](#代码托管与持续集成)（3）
- [浏览器与移动端测试](#浏览器与移动端测试)（5） · [联网检索与网页提取](#联网检索与网页提取)（8） · [数据库与查询分析](#数据库与查询分析)（7）
- [知识库与长期记忆](#知识库与长期记忆)（6） · [论文检索与 AI 实验](#论文检索与-ai-实验)（6） · [文档处理与办公协作](#文档处理与办公协作)（4）
- [团队沟通与自动化](#团队沟通与自动化)（4） · [界面设计与图表绘制](#界面设计与图表绘制)（5） · [三维创作与游戏开发](#三维创作与游戏开发)（3）
- [地图与空间分析](#地图与空间分析)（3） · [云平台与故障排查](#云平台与故障排查)（5） · [内容趋势与公开资料](#内容趋势与公开资料)（2）

### 怎么读这份清单

- 星标为 **2026-12-18** 通过 GitHub API 获取的仓库快照。分类内按星标降序排列，点击数字可查看仓库的星标页面。60 个条目所在仓库至少有 1,000 颗星，另有 10 个标为「补充」的地区服务或专用工具。
- 「共仓」表示多个服务或更大的产品共用仓库，如 [MCP 参考实现](https://github.com/modelcontextprotocol/servers)下的 5 个条目共享同一星标数。星标无法反映某个服务的实际安装量或可靠性。
- 已排除核对时归档的仓库。「低频」表示仓库最近一次推送早于 2026-01-01。接入前核对最新版本、维护说明、依赖、权限和费用。
- 案例是可改写的任务提示。除[已验证的文档查询](quickstart.md#查询公开文档)外，按上游说明编写，未逐项实测。只用公开或自建示例数据。把只读范围落实到工具权限、数据库账号或独立工作区，提示词里的「只读」无法替代权限控制。

## 文件与本地工作区

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [Filesystem](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem) | [92,991](https://github.com/modelcontextprotocol/servers/stargazers) · 共仓 | 在指定目录内列文件、读文本或编辑文件，支持只读模式。 | 只读本仓库的 harness 目录，列出 Python 文件和各自定义的函数。 |
| [Git](https://github.com/modelcontextprotocol/servers/tree/main/src/git) | [92,991](https://github.com/modelcontextprotocol/servers/stargazers) · 共仓 | 在本地仓库查看提交、变更和分支。 | 比较最近两次提交，把新增文件与修改文件分开列出。 |
| [Time](https://github.com/modelcontextprotocol/servers/tree/main/src/time) | [92,991](https://github.com/modelcontextprotocol/servers/stargazers) · 共仓 | 按时区名称查询时间和换算时刻。 | 把上海 20:00 换算成东京时间，给出两个时区名。 |
| [Desktop Commander](https://github.com/wonderwhy-er/DesktopCommanderMCP) | [10,643](https://github.com/wonderwhy-er/DesktopCommanderMCP/stargazers) | 在本机搜索文件、编辑文本或运行终端命令。 | 只在空白练习目录搜索 TODO，返回文件名、行号和原文，不执行命令。 |

## 代码理解与开发文档

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [Context7](https://github.com/upstash/context7) | [66,594](https://github.com/upstash/context7/stargazers) | 按库和版本检索文档与代码片段。 | 查 Next.js 15 的 cookies() 如何调用，给一个最小示例和文档出处。 |
| [Codebase Memory](https://github.com/DeusData/codebase-memory-mcp) | [50,132](https://github.com/DeusData/codebase-memory-mcp/stargazers) · 共仓 | 把源码的定义和依赖关系建成本地图谱。 | 从示例项目入口追到解析器，列出中间调用的函数及文件。 |
| [Serena](https://github.com/oraios/serena) | [32,347](https://github.com/oraios/serena/stargazers) | 使用语言服务进行符号级搜索、引用定位与重构。 | 查找示例项目中 parseDate 的定义和引用，排除其他模块的同名函数。 |
| [Claude Context](https://github.com/zilliztech/claude-context) | [12,788](https://github.com/zilliztech/claude-context/stargazers) | 建立代码向量索引，用自然语言检索相关实现。 | 只查已索引的公开练习库，找出处理空输入的三个位置，附文件路径。 |
| [Next.js DevTools](https://github.com/vercel/next-devtools-mcp) | [836](https://github.com/vercel/next-devtools-mcp/stargazers) · 补充 | 连接 Next.js 开发服务，读取路由、错误和开发状态。 | 查看本地 Next.js 16 演示应用的报错，定位第一条错误对应的页面。 |

## 代码托管与持续集成

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [GitHub](https://github.com/github/github-mcp-server) | [35,358](https://github.com/github/github-mcp-server/stargazers) | 读取仓库、Issue、PR 和 Actions，也可按权限执行写入。 | 只读分析一个公开 PR，列出改动文件、失败检查和待补测试，不评论。 |
| [GitLab 社区服务](https://github.com/zereight/gitlab-mcp) | [2,160](https://github.com/zereight/gitlab-mcp/stargazers) | 查询 GitLab 合并请求、流水线和作业日志。 | 找出示例流水线最早失败的作业，摘出首条错误和对应阶段。 |
| [Azure DevOps](https://github.com/microsoft/azure-devops-mcp) | [2,118](https://github.com/microsoft/azure-devops-mcp/stargazers) | 查询工作项、代码仓库和构建。官方优先推荐远程服务。 | 比较演示项目最近五次构建，列出失败步骤重复出现的次数。 |

## 浏览器与移动端测试

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [Chrome DevTools](https://github.com/ChromeDevTools/chrome-devtools-mcp) | [63,902](https://github.com/ChromeDevTools/chrome-devtools-mcp/stargazers) | 读取控制台和网络记录，采集浏览器性能轨迹。 | 为本地演示页记录一次加载，列出最大内容绘制对应的元素及耗时。 |
| [Playwright](https://github.com/microsoft/playwright-mcp) | [41,204](https://github.com/microsoft/playwright-mcp/stargazers) | 根据可访问性快照定位控件，复现界面交互。 | 在本地待办页新增两项，勾选第一项，核对未完成列表只剩第二项。 |
| [Mobile MCP](https://github.com/mobile-next/mobile-mcp) | [11,445](https://github.com/mobile-next/mobile-mcp/stargazers) | 通过辅助功能树操作 iOS 和 Android 应用。 | 在两个模拟器中打开同一示例页，比较返回按钮的可访问性标签。 |
| [Browser MCP](https://github.com/BrowserMCP/mcp) | [7,509](https://github.com/BrowserMCP/mcp/stargazers) | 通过扩展连接已有的浏览器标签页。 | 在独立测试配置中打开公开教程，提取一级标题和目录链接。 |
| [MobileBuildMCP](https://github.com/getsentry/MobileBuildMCP) | [6,667](https://github.com/getsentry/MobileBuildMCP/stargazers) · 共仓 | 构建和测试苹果平台工程，原名 XcodeBuildMCP。 | 在 iOS 模拟器中运行示例工程的测试，列出失败用例和断言。 |

## 联网检索与网页提取

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [Fetch](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch) | [92,991](https://github.com/modelcontextprotocol/servers/stargazers) · 共仓 | 获取指定 URL 的内容并转为适合阅读的文本。 | 只读取 Python 官方教程首页，列出适合初学者的三个章节。 |
| [Apify](https://github.com/apify/apify-mcp-server) | [21,414](https://github.com/apify/apify-mcp-server/stargazers) | 检索并调用 Apify 平台上的数据采集程序。 | 只查找能提取公开文档目录的 Actor，对比输入字段，不运行付费任务。 |
| [Firecrawl](https://github.com/firecrawl/firecrawl-mcp-server) | [8,090](https://github.com/firecrawl/firecrawl-mcp-server/stargazers) | 提取网页正文、抓取站点或将内容转成结构化数据。 | 把 Python 官方教程目录提取成章节名和链接，保留原顺序。 |
| [Exa](https://github.com/exa-labs/exa-mcp-server) | [5,346](https://github.com/exa-labs/exa-mcp-server/stargazers) | 按语义搜索网页并提取相关内容。 | 找三份 WebAssembly 入门的一手资料，说明每份适合解决什么问题。 |
| [Perplexity](https://github.com/perplexityai/modelcontextprotocol) | [2,700](https://github.com/perplexityai/modelcontextprotocol/stargazers) | 连接搜索与研究接口，返回带来源的回答。 | 对照两座天文台的公开介绍，列出各自主望远镜的口径和出处。 |
| [Tavily](https://github.com/tavily-ai/tavily-mcp) | [2,532](https://github.com/tavily-ai/tavily-mcp/stargazers) | 组合网页搜索和批量内容提取。 | 比较 Python 3.12 和 3.13 的官方更新说明，列出调试相关变化及出处。 |
| [Brave Search](https://github.com/brave/brave-search-mcp-server) | [1,643](https://github.com/brave/brave-search-mcp-server/stargazers) | 通过 Brave Search API 检索网页、新闻等内容。 | 找两篇公开天文观测新闻，对照发布日期和实际观测日期。 |
| [Jina Reader](https://github.com/jina-ai/MCP) | [943](https://github.com/jina-ai/MCP/stargazers) · 补充 | 将网页或 PDF 转为 Markdown，也能按问题提取相关段落。 | 从一篇公开论文里提取描述数据划分的段落，标出处。 |

## 数据库与查询分析

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox) | [17,293](https://github.com/googleapis/mcp-toolbox/stargazers) | 为不同数据库提供预置工具或自定义参数化查询。 | 只调用事先配置的图书检索工具，查询天文学分类的前三条书名。 |
| [DBHub](https://github.com/bytebase/dbhub) | [4,160](https://github.com/bytebase/dbhub/stargazers) | 连接多种 SQL 数据库，浏览结构和执行查询。 | 在练习 SQLite 库里找出包含 title 列的表，不读取数据行。 |
| [Postgres MCP Pro](https://github.com/crystaldba/postgres-mcp) | [3,554](https://github.com/crystaldba/postgres-mcp/stargazers) | 分析 PostgreSQL 执行计划、索引和数据库状态。 | 对练习库里的书名查询做 EXPLAIN，说明是否走索引，不建索引。 |
| [Supabase](https://github.com/supabase/mcp) | [3,062](https://github.com/supabase/mcp/stargazers) | 按项目访问数据库、开发文档和调试信息。 | 限定为只读演示项目，列出公开 schema 中的表及主键。 |
| [MongoDB](https://github.com/mongodb-js/mongodb-mcp-server) | [1,173](https://github.com/mongodb-js/mongodb-mcp-server/stargazers) | 查看集合结构、文档和聚合结果。 | 从 sample_mflix.movies 归纳常用字段及类型，不输出整条记录。 |
| [ClickHouse](https://github.com/ClickHouse/mcp-clickhouse) | [935](https://github.com/ClickHouse/mcp-clickhouse/stargazers) · 补充 | 浏览库表并执行分析查询。 | 在虚构观测记录表中按月统计观测次数，按月份排序。 |
| [DuckDB 与 MotherDuck](https://github.com/motherduckdb/mcp-server-motherduck) | [548](https://github.com/motherduckdb/mcp-server-motherduck/stargazers) · 补充 | 在本地 DuckDB 或 MotherDuck 数据库上执行 SQL 分析。 | 只读查询练习库，按季节汇总虚构降雨量，给出单位。 |

## 知识库与长期记忆

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [Memory](https://github.com/modelcontextprotocol/servers/tree/main/src/memory) | [92,991](https://github.com/modelcontextprotocol/servers/stargazers) · 共仓 | 以实体、关系和观察记录维护知识图谱。 | 在已有的虚构星图中列出天体和它所属的星座，缺少的关系标未知。 |
| [WeKnora](https://github.com/Tencent/WeKnora) | [39,676](https://github.com/Tencent/WeKnora/stargazers) · 共仓 | 为选定知识库创建内置 MCP 端点，按范围提供检索。 | 只在公开天文读本库查找月相变化的说明，标出来源文档。 |
| [Graphiti](https://github.com/getzep/graphiti/tree/main/mcp_server) | [33,659](https://github.com/getzep/graphiti/stargazers) · 共仓 | 实验性服务，按时间和语义检索图谱中的事实与关系。 | 在虚构天文社图谱中列出历任主持人及交接日期。 |
| [Obsidian](https://github.com/MarkusPfundstein/mcp-obsidian) | [4,584](https://github.com/MarkusPfundstein/mcp-obsidian/stargazers) | 通过 Local REST API 社区插件读写笔记库。 | 只在演示库搜索含「流星雨」的笔记，列出标题和文件路径。 |
| [Qdrant](https://github.com/qdrant/mcp-server-qdrant) | [1,591](https://github.com/qdrant/mcp-server-qdrant/stargazers) | 在向量集合中存储和查找语义相近的资料。 | 从已建好的公开教程集合里找出最接近「前缀缓存」的三段材料。 |
| [Milvus](https://github.com/zilliztech/mcp-server-milvus) | [246](https://github.com/zilliztech/mcp-server-milvus/stargazers) · 补充 | 检查集合结构并对已索引的向量进行检索。 | 检查演示集合的向量字段及维度，再用已有样例向量找最近的三个编号。 |

## 论文检索与 AI 实验

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [PAL](https://github.com/BeehiveInnovations/pal-mcp-server) | [11,928](https://github.com/BeehiveInnovations/pal-mcp-server/stargazers) | 协调多个模型进行方案比较、代码审阅和调试。 | 只提交虚构的排序函数，请两种模型分别找边界条件，合并成测试清单。 |
| [Zotero](https://github.com/54yyyu/zotero-mcp) | [6,479](https://github.com/54yyyu/zotero-mcp/stargazers) | 搜索文献库、读取条目元数据和笔记。 | 在只含公开论文的样例库中查找 RAG 综述，按年份列出标题与 DOI。 |
| [arXiv](https://github.com/blazickjp/arxiv-mcp-server) | [3,346](https://github.com/blazickjp/arxiv-mcp-server/stargazers) | 检索预印本，读取可用的 LaTeX 分节和引文信息。 | 读取 arXiv 1706.03762，列出方法部分的小节标题并给出 BibTeX。 |
| [Jupyter](https://github.com/datalayer/jupyter-mcp-server) | [1,348](https://github.com/datalayer/jupyter-mcp-server/stargazers) | 连接 Jupyter Notebook，读取或运行单元格。 | 只读演示笔记本，找出引用了尚未定义变量的单元格，不执行代码。 |
| [Hugging Face](https://github.com/huggingface/hf-mcp-server) | [332](https://github.com/huggingface/hf-mcp-server/stargazers) · 补充 | 查询 Hub 的模型、数据集和论文，按配置访问更多工具。 | 找三个中文嵌入模型，列出模型卡链接和许可，未标注的留空。 |
| [魔搭 ModelScope](https://github.com/modelscope/modelscope-mcp-server) | [25](https://github.com/modelscope/modelscope-mcp-server/stargazers) · 补充 · 低频 | 检索模型、数据集和创空间。较早的官方实现，接入前复核兼容性。 | 搜索两套公开中文问答数据集，给出数据集主页和用途。 |

## 文档处理与办公协作

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [MarkItDown](https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp) | [202,570](https://github.com/microsoft/markitdown/stargazers) · 共仓 | 把 PDF、演示文稿等转为 Markdown，便于检索与复核。 | 把一份公开活动手册转为 Markdown，核对目录和小标题。 |
| [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR/blob/main/docs/version3.x/integrations/mcp_server.md) | [94,650](https://github.com/PaddlePaddle/PaddleOCR/stargazers) · 共仓 | 从图像或扫描件提取文字、表格和版面结构。 | 用 PP-StructureV3 识别一张虚构观测表，标出读不清的单元格。 |
| [Excel MCP](https://github.com/haris-musa/excel-mcp-server) | [4,430](https://github.com/haris-musa/excel-mcp-server/stargazers) | 读取与编辑电子表格，处理公式与工作表。 | 只读检查练习工作簿中合计公式的范围，标出遗漏的行。 |
| [Google Workspace 社区服务](https://github.com/taylorwilsdon/google_workspace_mcp) | [3,674](https://github.com/taylorwilsdon/google_workspace_mcp/stargazers) | 连接 Google Docs、Drive、日历等工具。 | 只读比较两份公开活动日程的副本，列出时间冲突，不创建日历事件。 |

## 团队沟通与自动化

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [n8n MCP](https://github.com/czlonkowski/n8n-mcp) | [23,422](https://github.com/czlonkowski/n8n-mcp/stargazers) | 检索节点说明、检查参数并验证自动化流程。 | 检查虚构的定时提醒流程，列出缺失参数，不部署也不执行。 |
| [Atlassian 社区服务](https://github.com/sooperset/mcp-atlassian) | [6,226](https://github.com/sooperset/mcp-atlassian/stargazers) | 连接 Jira 工作项与 Confluence 文档。 | 对照演示工单和公开规格副本，标出尚无验收条件的需求。 |
| [Slack 社区服务](https://github.com/korotovsky/slack-mcp-server) | [1,933](https://github.com/korotovsky/slack-mcp-server/stargazers) | 检索已授权的频道历史和讨论串。 | 只读测试频道中的虚构读书会讨论，整理已确认的书目，不发消息。 |
| [飞书与 Lark OpenAPI](https://github.com/larksuite/lark-openapi-mcp) | [893](https://github.com/larksuite/lark-openapi-mcp/stargazers) · 补充 · 共仓 · 低频 | 按开放平台权限调用文档等 API，可限定工具范围。 | 只读自建练习文档的标题和小节，提取活动清单，不分享文档。 |

## 界面设计与图表绘制

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [shadcn/ui](https://github.com/shadcn-ui/ui/tree/main/packages/shadcn/src/mcp) | [130,939](https://github.com/shadcn-ui/ui/stargazers) · 共仓 | 通过组件注册表检索组件、用法与示例。 | 找出带校验提示的表单示例，列出所需组件，暂不安装。 |
| [Framelink](https://github.com/GLips/Figma-Context-MCP) | [16,458](https://github.com/GLips/Figma-Context-MCP/stargazers) | 社区实现，提取 Figma 设计节点的布局、颜色和字体。 | 从自制卡片样稿读出内边距和字号，整理成 CSS 变量。 |
| [draw.io](https://github.com/jgraph/drawio-mcp) | [6,000](https://github.com/jgraph/drawio-mcp/stargazers) | 把 Mermaid、XML 或 CSV 转为可编辑的图表。 | 将读取、验证、通过或重试四个步骤画成流程图，保留失败分支。 |
| [Excalidraw](https://github.com/excalidraw/excalidraw-mcp) | [5,769](https://github.com/excalidraw/excalidraw-mcp/stargazers) | 在支持 MCP Apps 的客户端中展示手绘风格的交互图。 | 画一张编辑器、MCP 客户端和两个服务端的连接示意图。 |
| [AntV Chart](https://github.com/antvis/mcp-server-chart) | [4,444](https://github.com/antvis/mcp-server-chart/stargazers) | 按数据类型生成统计图，部分配置会使用远程渲染。 | 把虚构的 A、B、C 三晚流星数 2、3、5 画成柱状图，纵轴单位为颗。 |

## 三维创作与游戏开发

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) | [39,821](https://github.com/ahujasid/mcp-for-blender/stargazers) | 通过 Blender 扩展查看和操作场景，原名 blender-mcp。 | 在空白场景用几何体搭一座虚构观测台，给出预览，不覆盖文件。 |
| [Unity MCP](https://github.com/CoplayDev/unity-mcp) | [16,793](https://github.com/CoplayDev/unity-mcp/stargazers) | 连接 Unity 编辑器，查看场景对象、组件和控制台。 | 在示例场景列出所有相机及其挂载组件，不修改场景。 |
| [Godot MCP](https://github.com/Coding-Solo/godot-mcp) | [7,151](https://github.com/Coding-Solo/godot-mcp/stargazers) | 启动 Godot 示例工程，控制运行并抓取调试输出。 | 运行自建的空白工程，列出启动期间的首条警告，没有则注明。 |

## 地图与空间分析

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [QGIS MCP](https://github.com/jjsantos01/qgis_mcp) | [1,189](https://github.com/jjsantos01/qgis_mcp/stargazers) · 低频 | 借助 QGIS 插件读取项目、操作图层和执行空间分析。 | 列出练习地图的图层和坐标参考系，指出坐标系不同的图层。 |
| [百度地图](https://github.com/baidu-maps/mcp) | [452](https://github.com/baidu-maps/mcp/stargazers) · 补充 · 低频 | 查询地点、地理编码和出行路线。 | 对比两个公开博物馆之间的步行与公交方案，列出距离和预计用时。 |
| [Mapbox](https://github.com/mapbox/mcp-server) | [379](https://github.com/mapbox/mcp-server/stargazers) · 补充 | 提供地理编码、兴趣点搜索、路径与时间矩阵。 | 计算三个公开地标两两之间的步行时间矩阵，标明单位。 |

## 云平台与故障排查

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [Cloudflare Docs](https://github.com/cloudflare/mcp-server-cloudflare/tree/main/apps/docs-ai-search) | [4,546](https://github.com/cloudflare/mcp-server-cloudflare/stargazers) · 共仓 | 检索 Cloudflare 官方开发文档，无需管理云资源。 | 查询 Workers 的 fetch 处理函数接收哪些参数，附官方页面。 |
| [Grafana](https://github.com/grafana/mcp-grafana) | [3,795](https://github.com/grafana/mcp-grafana/stargazers) | 搜索仪表盘，查询指标与日志。 | 在演示环境对比最近 30 分钟的请求速率与错误率，标出峰值时刻。 |
| [Kubernetes](https://github.com/containers/kubernetes-mcp-server) | [2,341](https://github.com/containers/kubernetes-mcp-server/stargazers) | 查看 Kubernetes 或 OpenShift 的资源、状态和事件。 | 只读检查 demo 命名空间未就绪的 Pod，列出最近一条相关事件。 |
| [Terraform](https://github.com/hashicorp/terraform-mcp-server) | [1,571](https://github.com/hashicorp/terraform-mcp-server/stargazers) | 查询 Terraform Registry 的模块、提供商与文档。 | 比较一个公开模块两个版本的必填参数，不运行部署。 |
| [Sentry](https://github.com/getsentry/toolkit) | [1,003](https://github.com/getsentry/toolkit/stargazers) · 共仓 | 定位异常、受影响的版本和关联事件。MCP 代码已迁入 Toolkit。 | 按版本归纳测试项目的示例异常，找出首次出现的版本，不更新工单。 |

## 内容趋势与公开资料

| MCP Server | GitHub ★ | 简介 | 使用案例 |
| --- | ---: | --- | --- |
| [TrendRadar](https://github.com/sansan0/TrendRadar) | [64,485](https://github.com/sansan0/TrendRadar/stargazers) · 共仓 | 查询已采集的热点记录，比较平台和关键词趋势。 | 在已有的公开新闻样本中搜索「日食」，按日期汇总相关标题数。 |
| [小红书社区服务](https://github.com/xpzouying/xiaohongshu-mcp) | [17,789](https://github.com/xpzouying/xiaohongshu-mcp/stargazers) | 登录后可搜索笔记和读取详情，也包含发布等写入操作。 | 只查公开的天文摄影笔记，总结常见主题，不收集作者信息或互动。 |

## 继续查找

[官方 Registry](https://registry.modelcontextprotocol.io/) 可按名称查服务和发布信息。[Awesome MCP Servers](https://github.com/punkpeye/awesome-mcp-servers) 收录更多社区实现。发现同名项目时，先核对发布者、源代码和服务地址。可用 [MCP Inspector](https://modelcontextprotocol.io/docs/tools/inspector) 逐项查看工具和参数。

[回到分类目录](#分类目录) · [比较开发工具](clients.md) · [WorkBuddy 与 CodeBuddy](china.md) · [查看接入示例](quickstart.md)
