# Agent Skills、MCP、Prompt 与 Harness 实践

一份中文智能体实践手册。用 Prompt 说清任务，用 Skill 复用工作方法，通过 MCP 连接外部工具，再用 Harness 控制执行和验收。

| 入口 | 内容 |
| --- | --- |
| [Agent Skills 清单](#目录) | 来自 71 个 GitHub 仓库的 335 个 Skill，覆盖 54 个主题，包括开发、创作、办公、教学和专业应用。 |
| [热门 MCP Server](mcp/README.md) | 15 类、70 个服务，附 GitHub 星标、中文简介和使用案例。[第一次调用与排错](mcp/quickstart.md) |
| [Antigravity 与 AI 编程工具](mcp/clients.md) | 对照 15 款开发工具的 MCP 接入方式，覆盖桌面应用、编辑器和命令行。 |
| [国内 AI 工具与 MCP](mcp/china.md) | 新增 20 款办公助手、编程工具和智能体平台，含 [WorkBuddy 日程校对](mcp/china.md#用-workbuddy-核对活动日程) 与 [WorkBuddy Code（原 CodeBuddy）接口核对](mcp/china.md#用-workbuddy-code-核对接口)。 |
| [Agent Harness 工程实践](harness/README.md) | 用离线示例理解执行循环和验收，按任务选读 24 个项目与代码示例、9 篇官方实践和 [11 个配套 Skill](#harness-设计与执行循环)。 |
| [前沿 Skill 选读](#前沿-skill-选读) | 71 个 Skill，涵盖上下文压缩、智能体评测、推理仿真与机器人策略等 14 个主题，附 3 个对照练习和 9 条上游动态。 |
| [Prompt 实践](prompts/README.md) | 12 个练习，覆盖软件工程、数据与大模型、写作与研究，并附通用模板。 |
| [Codex 与 Claude 多轮对话](prompts/workflows.md) | 分轮澄清需求、定位缺陷、核对回答依据和交接工作。 |
| [官方与社区案例](prompts/resources/README.md) | 78 个资料入口，涵盖 ChatGPT、Codex、Claude、Gemini、千问、DeepSeek 及开发者社区。 |
| [ModelScope 开放权重模型](prompts/resources/modelscope.md) | 31 个代表权重版本，附模型卡、原厂文档、许可与对照练习。 |
| [Skill 短实测](#短实测) | 3 个可复现案例，包含 TDD、CSV 质量检查和 PDF 表格提取。 |

Agent Skill 是供 Codex、Claude Code、Antigravity 等工具按需加载的任务指引。清单中的 Skill 名称链接到上游 `SKILL.md`，安装量链接到对应的统计页。

安装量取自 [skills.sh](https://skills.sh/)。前 38 个主题采用 **2026-12-01** 的统计，后 16 个主题采用 **2026-12-18** 的统计。各主题按累计安装量降序排列，K 表示千，M 表示百万，`—` 表示未查到可核实的数字。安装量仅供参考，选用前请确认所需的工具、权限和费用。

## 目录

- [按任务选 Skill](#按任务选-skill) · [短实测](#短实测) · [选装一个 Skill](#选装一个-skill)
- [产品需求与系统设计](#产品需求与系统设计) · [编码协作与代码审查](#编码协作与代码审查) · [测试与调试](#测试与调试) · [前端与移动开发](#前端与移动开发)
- [界面与视觉设计](#界面与视觉设计) · [系统编程与语言](#系统编程与语言) · [后端开发与数据库](#后端开发与数据库) · [云运维与部署](#云运维与部署)
- [安全与依赖审计](#安全与依赖审计) · [大模型应用与智能体](#大模型应用与智能体) · [机器学习与模型训练](#机器学习与模型训练) · [模型推理与部署](#模型推理与部署)
- [数据工程与科研](#数据工程与科研) · [文档与知识管理](#文档与知识管理) · [办公协作与浏览器自动化](#办公协作与浏览器自动化) · [客户支持与知识库](#客户支持与知识库)
- [内容营销与增长](#内容营销与增长) · [图像与音视频制作](#图像与音视频制作) · [游戏开发](#游戏开发)

- [文档写作与编辑](#文档写作与编辑) · [视频策划与剪辑](#视频策划与剪辑) · [品牌设计与图像创作](#品牌设计与图像创作) · [界面原型与设计系统](#界面原型与设计系统)
- [演示与专业出版](#演示与专业出版) · [配乐与音频后期](#配乐与音频后期) · [三维建模与角色动画](#三维建模与角色动画) · [小说创作与互动叙事](#小说创作与互动叙事)
- [翻译与内容发布](#翻译与内容发布) · [电子表格与数据报告](#电子表格与数据报告) · [项目协调与产品运营](#项目协调与产品运营) · [人力资源与招聘](#人力资源与招聘)
- [销售与客户关系](#销售与客户关系) · [财务与经营分析](#财务与经营分析) · [电商运营与商品管理](#电商运营与商品管理) · [课堂教学与学习评估](#课堂教学与学习评估)
- [科研方法与实验设计](#科研方法与实验设计) · [地理信息与地图制图](#地理信息与地图制图) · [参数化建模与数字制造](#参数化建模与数字制造)

- [前沿 Skill 选读](#前沿-skill-选读) · [跨会话开发与并行实现](#跨会话开发与并行实现) · [持久化智能体与沙箱](#持久化智能体与沙箱) · [上下文管理与压缩实验](#上下文管理与压缩实验)
- [智能体评测与轨迹回放](#智能体评测与轨迹回放) · [联网研究与知识整理](#联网研究与知识整理) · [通过 MCP 分享成果](#通过-mcp-分享成果) · [桌面交互与移动端验证](#桌面交互与移动端验证)
- [自动实验与模型可解释性](#自动实验与模型可解释性) · [强化学习与推理加速](#强化学习与推理加速) · [推理容量规划与端侧部署](#推理容量规划与端侧部署) · [机器人策略与物理仿真](#机器人策略与物理仿真)
- [可编程设计与空间交互](#可编程设计与空间交互) · [多模态创作与质量评估](#多模态创作与质量评估) · [实时语音与视频理解](#实时语音与视频理解)
- [Harness 设计与执行循环](#harness-设计与执行循环) · [Harness 验收与迭代](#harness-验收与迭代) · [离线示例](harness/README.md#运行离线示例)
- [MCP 服务分类](mcp/README.md#分类目录) · [开发工具对照](mcp/clients.md) · [国内工具与平台](mcp/china.md) · [MCP 查询实测](mcp/quickstart.md#查询公开文档)

## 按任务选 Skill

| 任务 | Skill 搭配 | 起步练习 |
| --- | --- | --- |
| 把功能想法变成开发计划 | `grill-with-docs` → `writing-plans` → `tdd` | 为团队权限功能明确角色、边界和验收行为，再写第一个测试。 |
| 修复 Web 页面回归 | `systematic-debugging` → `playwright-cli` | 复现登录后跳转失败，保存浏览器轨迹并验证修复。 |
| 给服务补上 CI 与监控 | `github-actions-templates` → `grafana-dashboards` | 配置提交后自动构建和测试，再把请求量、错误率和延迟放到同一张仪表盘。 |
| 搭建文档问答 | `rag-implementation` → `langchain-eval-engineering` | 准备一组标注了出处的问答，分别检查能否检索到证据，以及回答是否引用这些证据。 |
| 部署模型 | `hf-mem` → `llama-cpp` 或 `serving-llms-vllm` | 先估算显存，再按本地试用或并发服务的需求选择运行时，测量首个 token 的延迟和吞吐量。 |
| 把数据整理成汇报 | `exploratory-data-analysis` → `xlsx` → `pptx` | 找出虚构订单样例中变化明显的指标，整理成数据表和一页汇报。 |
| 处理常见客服问题 | `ticket-triage` → `draft-response` → `kb-article` | 给工单定优先级并拟回复，确认解决步骤后再写成可复用的知识库文章。 |

## 短实测

以下案例记录了 2026-12-01 的运行环境、输入预览、实际结果和复现步骤。每篇都附有可复制的任务提示，以及指向实测时所用版本的 Skill 链接。

| 案例 | 运行条件 | 实际结果 |
| --- | --- | --- |
| [TDD 事件计数与去重](examples/tdd-event-counts/README.md) | Python 标准库 `unittest` | 两轮测试分别发现漏计和重复计数，最终两条测试通过。 |
| [CSV 缺失与集合重叠检查](examples/eda-csv/README.md) | Python 标准库与上游 EDA 脚本 | 扫描 6 行，检出 2 个缺失值和 1 台跨训练集与测试集的设备。 |
| [PDF 跨页订单提取](examples/pdf-table/README.md) | Python、ReportLab 和 pdfplumber，另用 Poppler 核对渲染。 | 从两页提取 3 条明细，合计 67.30 美元。 |

## 选装一个 Skill

在项目目录运行以下命令，安装 Matt Pocock 用于需求澄清的 `grill-with-docs`。 [Skills CLI 文档](https://github.com/vercel-labs/skills)

```bash
npx skills add mattpocock/skills --skill grill-with-docs
```

浏览器、办公平台和云服务相关的 Skill 可能需要 CLI、登录或插件。配置方式见上游项目的接入说明。

## 产品需求与系统设计

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [grill-me](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md) | `mattpocock/skills` | 通过一连串具体问题梳理想法，逐步确认目标、约束和待定决策。 | [1.6M](https://skills.sh/mattpocock/skills/grill-me) |
| [grill-with-docs](https://github.com/mattpocock/skills/blob/main/skills/engineering/grill-with-docs/SKILL.md) | `mattpocock/skills` | 结合现有项目文档澄清需求，把领域术语和设计决定补进文档。 | [1.4M](https://skills.sh/mattpocock/skills/grill-with-docs) |
| [domain-modeling](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md) | `mattpocock/skills` | 从业务流程提炼实体、规则和边界，为设计与实现建立统一术语。 | [1.1M](https://skills.sh/mattpocock/skills/domain-modeling) |
| [to-spec](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md) | `mattpocock/skills` | 把讨论结果写成功能规格，再发布到项目的工单系统。 | [871.3K](https://skills.sh/mattpocock/skills/to-spec) |
| [to-tickets](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md) | `mattpocock/skills` | 把规格拆成可独立验证的工单，记录任务之间的依赖和阻塞关系。 | [866.4K](https://skills.sh/mattpocock/skills/to-tickets) |
| [architecture-decision-records](https://github.com/wshobson/agents/blob/main/plugins/documentation-generation/skills/architecture-decision-records/SKILL.md) | `wshobson/agents` | 记录关键技术决策的背景、备选方案和取舍，方便后续复查。 | [26.9K](https://skills.sh/wshobson/agents/architecture-decision-records) |
| [architecture-patterns](https://github.com/wshobson/agents/blob/main/plugins/backend-development/skills/architecture-patterns/SKILL.md) | `wshobson/agents` | 用整洁架构、六边形架构与领域驱动设计组织复杂后端。 | [26.1K](https://skills.sh/wshobson/agents/architecture-patterns) |

## 编码协作与代码审查

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [triage](https://github.com/mattpocock/skills/blob/main/skills/engineering/triage/SKILL.md) | `mattpocock/skills` | 核实并分类 Issue 和外部 PR，整理问题说明，方便开发者接手。 | [1.1M](https://skills.sh/mattpocock/skills/triage) |
| [code-review](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md) | `mattpocock/skills` | 审查指定 Git 基线之后的改动，检查项目约定、设计取舍和不必要的复杂性。 | [958.2K](https://skills.sh/mattpocock/skills/code-review) |
| [writing-plans](https://github.com/obra/superpowers/blob/main/skills/writing-plans/SKILL.md) | `obra/superpowers` | 把已确定的方案拆成实现步骤，并注明文件路径与验证命令。 | [322.2K](https://skills.sh/obra/superpowers/writing-plans) |
| [verification-before-completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md) | `obra/superpowers` | 在宣称完成前运行实际检查，并用最新输出支撑结论。 | [297.1K](https://skills.sh/obra/superpowers/verification-before-completion) |
| [using-git-worktrees](https://github.com/obra/superpowers/blob/main/skills/using-git-worktrees/SKILL.md) | `obra/superpowers` | 为并行分支准备隔离的 Git 工作区，先验证基础状态再开始修改。 | [250.5K](https://skills.sh/obra/superpowers/using-git-worktrees) |

## 测试与调试

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [tdd](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md) | `mattpocock/skills` | 先写一条会失败的测试，完成最小实现后再重构。适合开发功能和修复缺陷。 | [1.3M](https://skills.sh/mattpocock/skills/tdd) |
| [diagnosing-bugs](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md) | `mattpocock/skills` | 建立可重复的反馈循环，逐个验证假设，定位复杂缺陷和性能回退。 | [994.6K](https://skills.sh/mattpocock/skills/diagnosing-bugs) |
| [systematic-debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) | `obra/superpowers` | 先追踪现象和根因，再用最小改动验证修复，适合回归和集成故障。 | [355.6K](https://skills.sh/obra/superpowers/systematic-debugging) |
| [playwright-cli](https://github.com/microsoft/playwright-cli/blob/main/skills/playwright-cli/SKILL.md) | `microsoft/playwright-cli` | 通过 CLI 控制浏览器、记录操作轨迹并调试 Playwright 测试。 | [231.8K](https://skills.sh/microsoft/playwright-cli/playwright-cli) |
| [webapp-testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | `anthropics/skills` | 用 Playwright 跑本地 Web 应用的交互，截图并检查浏览器日志。 | [219.1K](https://skills.sh/anthropics/skills/webapp-testing) |
| [vitest](https://github.com/antfu/skills/blob/main/skills/vitest/SKILL.md) | `antfu/skills` | 在 Vite 项目里配置 Vitest，编写测试并处理 mock、覆盖率和快照。 | [50.1K](https://skills.sh/antfu/skills/vitest) |
| [python-testing-patterns](https://github.com/wshobson/agents/blob/main/plugins/python-development/skills/python-testing-patterns/SKILL.md) | `wshobson/agents` | 用 pytest 的 fixture、参数化和 mock 构建可维护的 Python 测试。 | [42.1K](https://skills.sh/wshobson/agents/python-testing-patterns) |
| [property-based-testing](https://github.com/trailofbits/skills/blob/main/plugins/property-based-testing/skills/property-based-testing/SKILL.md) | `trailofbits/skills` | 为数据转换、编码和状态逻辑定义不变量，让测试生成更多边界输入。 | [9.0K](https://skills.sh/trailofbits/skills/property-based-testing) |

## 前端与移动开发

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [vercel-react-best-practices](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md) | `vercel-labs/agent-skills` | 检查 React 和 Next.js 的请求瀑布、包体积与重渲染，找出性能瓶颈。 | [948.0K](https://skills.sh/vercel-labs/agent-skills/vercel-react-best-practices) |
| [vercel-composition-patterns](https://github.com/vercel-labs/agent-skills/blob/main/skills/composition-patterns/SKILL.md) | `vercel-labs/agent-skills` | 通过组件组合与状态共享，让 React 组件 API 更容易扩展。 | [482.4K](https://skills.sh/vercel-labs/agent-skills/vercel-composition-patterns) |
| [vercel-react-native-skills](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-native-skills/SKILL.md) | `vercel-labs/agent-skills` | 调整 React Native 与 Expo 的列表、布局和动画，改善移动端体验。 | [295.9K](https://skills.sh/vercel-labs/agent-skills/vercel-react-native-skills) |
| [shadcn](https://github.com/shadcn-ui/ui/blob/main/skills/shadcn/SKILL.md) | `shadcn-ui/ui` | 按项目配置查找、安装和组合 shadcn/ui 组件。 | [166.3K](https://skills.sh/shadcn-ui/ui/shadcn) |
| [vite](https://github.com/antfu/skills/blob/main/skills/vite/SKILL.md) | `antfu/skills` | 配置 Vite 的插件、别名、构建和 SSR，适合应用与组件库。 | [43.3K](https://skills.sh/antfu/skills/vite) |
| [vue](https://github.com/antfu/skills/blob/main/skills/vue/SKILL.md) | `antfu/skills` | 查阅 Vue 3 的响应式、组件和组合式 API 用法。 | [37.4K](https://skills.sh/antfu/skills/vue) |
| [nuxt](https://github.com/antfu/skills/blob/main/skills/nuxt/SKILL.md) | `antfu/skills` | 处理 Nuxt 的文件路由、数据获取、服务端 API 和部署配置。 | [25.2K](https://skills.sh/antfu/skills/nuxt) |
| [pinia](https://github.com/antfu/skills/blob/main/skills/pinia/SKILL.md) | `antfu/skills` | 设计类型清晰的 Vue store，处理派生状态、异步操作和跨组件共享。 | [21.0K](https://skills.sh/antfu/skills/pinia) |

## 界面与视觉设计

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | `anthropics/skills` | 为网页、应用和组件确定排版、色彩和交互方向，并落实到前端界面。 | [1.2M](https://skills.sh/anthropics/skills/frontend-design) |
| [web-design-guidelines](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/SKILL.md) | `vercel-labs/agent-skills` | 用界面规范审查可访问性、焦点、表单和其他常见体验问题。 | [927.2K](https://skills.sh/vercel-labs/agent-skills/web-design-guidelines) |
| [canvas-design](https://github.com/anthropics/skills/blob/main/skills/canvas-design/SKILL.md) | `anthropics/skills` | 把视觉概念落实成海报、图稿等静态设计，适合导出 PNG 或 PDF。 | [143.8K](https://skills.sh/anthropics/skills/canvas-design) |
| [brand-guidelines](https://github.com/anthropics/skills/blob/main/skills/brand-guidelines/SKILL.md) | `anthropics/skills` | 为材料应用 Anthropic 的品牌配色、字体和视觉规范。 | [125.9K](https://skills.sh/anthropics/skills/brand-guidelines) |
| [tailwind-design-system](https://github.com/wshobson/agents/blob/main/plugins/frontend-mobile-development/skills/tailwind-design-system/SKILL.md) | `wshobson/agents` | 用设计令牌和组件模式建立统一的 Tailwind 界面体系。 | [76.5K](https://skills.sh/wshobson/agents/tailwind-design-system) |
| [mobile-android-design](https://github.com/wshobson/agents/blob/main/plugins/ui-design/skills/mobile-android-design/SKILL.md) | `wshobson/agents` | 按照 Material Design 3 和 Jetpack Compose 的惯例设计 Android 界面。 | [27.5K](https://skills.sh/wshobson/agents/mobile-android-design) |
| [mobile-ios-design](https://github.com/wshobson/agents/blob/main/plugins/ui-design/skills/mobile-ios-design/SKILL.md) | `wshobson/agents` | 依据 Apple 的交互规范与 SwiftUI 模式设计 iOS 页面。 | [25.5K](https://skills.sh/wshobson/agents/mobile-ios-design) |

## 系统编程与语言

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [typescript-advanced-types](https://github.com/wshobson/agents/blob/main/plugins/javascript-typescript/skills/typescript-advanced-types/SKILL.md) | `wshobson/agents` | 用泛型、条件类型和映射类型表达复杂约束，减少重复的手写类型。 | [103.2K](https://skills.sh/wshobson/agents/typescript-advanced-types) |
| [rust-async-patterns](https://github.com/wshobson/agents/blob/main/plugins/systems-programming/skills/rust-async-patterns/SKILL.md) | `wshobson/agents` | 处理 Tokio 下的异步任务、并发原语、超时和错误传播。 | [22.8K](https://skills.sh/wshobson/agents/rust-async-patterns) |
| [modern-python](https://github.com/trailofbits/skills/blob/main/plugins/modern-python/skills/modern-python/SKILL.md) | `trailofbits/skills` | 用 uv、Ruff 等工具搭建或迁移 Python 项目，统一依赖和检查流程。 | [10.5K](https://skills.sh/trailofbits/skills/modern-python) |
| [golang-patterns](https://github.com/affaan-m/ECC/blob/main/skills/golang-patterns/SKILL.md) | `affaan-m/ECC` | 按 Go 惯例设计接口、处理错误并编写并发代码。 | [7.7K](https://skills.sh/affaan-m/ecc/golang-patterns) |
| [cpp-coding-standards](https://github.com/affaan-m/ECC/blob/main/skills/cpp-coding-standards/SKILL.md) | `affaan-m/ECC` | 按照现代 C++ 规范处理资源所有权、对象生命周期和类型安全。 | [7.7K](https://skills.sh/affaan-m/ecc/cpp-coding-standards) |

## 后端开发与数据库

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [supabase-postgres-best-practices](https://github.com/supabase/agent-skills/blob/main/skills/supabase-postgres-best-practices/SKILL.md) | `supabase/agent-skills` | 审查 PostgreSQL 的查询、索引、连接池、锁和行级访问策略。 | [503.9K](https://skills.sh/supabase/agent-skills/supabase-postgres-best-practices) |
| [supabase](https://github.com/supabase/agent-skills/blob/main/skills/supabase/SKILL.md) | `supabase/agent-skills` | 在 Supabase 应用中接入数据库、认证和存储，处理常见的服务端集成。 | [379.6K](https://skills.sh/supabase/agent-skills/supabase) |
| [stripe-best-practices](https://github.com/stripe/ai/blob/main/skills/stripe-best-practices/SKILL.md) | `stripe/ai` | 根据业务场景选择 Stripe Checkout、订阅或 Connect 等支付集成方式。 | [105.0K](https://skills.sh/stripe/ai/stripe-best-practices) |
| [nodejs-backend-patterns](https://github.com/wshobson/agents/blob/main/plugins/javascript-typescript/skills/nodejs-backend-patterns/SKILL.md) | `wshobson/agents` | 组织 Node.js 服务的路由、中间件、数据访问和错误处理。 | [51.5K](https://skills.sh/wshobson/agents/nodejs-backend-patterns) |
| [api-design-principles](https://github.com/wshobson/agents/blob/main/plugins/backend-development/skills/api-design-principles/SKILL.md) | `wshobson/agents` | 设计一致的 REST 或 GraphQL 接口，处理资源命名、错误和版本演进。 | [32.4K](https://skills.sh/wshobson/agents/api-design-principles) |
| [fastapi-templates](https://github.com/wshobson/agents/blob/main/plugins/api-scaffolding/skills/fastapi-templates/SKILL.md) | `wshobson/agents` | 用 FastAPI 搭建含依赖注入、数据模型、异步接口和测试的服务。 | [27.2K](https://skills.sh/wshobson/agents/fastapi-templates) |
| [springboot-patterns](https://github.com/affaan-m/ECC/blob/main/skills/springboot-patterns/SKILL.md) | `affaan-m/ECC` | 组织 Spring Boot 的 Web 层、服务层、数据访问和配置。 | [7.5K](https://skills.sh/affaan-m/ecc/springboot-patterns) |

## 云运维与部署

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [azure-diagnostics](https://github.com/microsoft/azure-skills/blob/main/skills/azure-diagnostics/SKILL.md) | `microsoft/azure-skills` | 用 Azure 监控指标和日志定位服务故障，并记录排查依据。 | [788.1K](https://skills.sh/microsoft/azure-skills/azure-diagnostics) |
| [azure-deploy](https://github.com/microsoft/azure-skills/blob/main/skills/azure-deploy/SKILL.md) | `microsoft/azure-skills` | 按项目已有的配置交付 Azure 资源和应用，检查部署结果。 | [786.1K](https://skills.sh/microsoft/azure-skills/azure-deploy) |
| [azure-kubernetes](https://github.com/microsoft/azure-skills/blob/main/skills/azure-kubernetes/SKILL.md) | `microsoft/azure-skills` | 规划和配置 Azure Kubernetes Service 集群，覆盖规格、网络、身份和上线前检查。 | [652.7K](https://skills.sh/microsoft/azure-skills/azure-kubernetes) |
| [wrangler](https://github.com/cloudflare/skills/blob/main/skills/wrangler/SKILL.md) | `cloudflare/skills` | 用 Wrangler 配置、调试和部署 Cloudflare Workers 及其资源绑定。 | [163.0K](https://skills.sh/cloudflare/skills/wrangler) |
| [workers-best-practices](https://github.com/cloudflare/skills/blob/main/skills/workers-best-practices/SKILL.md) | `cloudflare/skills` | 检查 Workers 的运行时限制、配置和可观测性，改善生产部署。 | [160.2K](https://skills.sh/cloudflare/skills/workers-best-practices) |
| [durable-objects](https://github.com/cloudflare/skills/blob/main/skills/durable-objects/SKILL.md) | `cloudflare/skills` | 在 Cloudflare Workers 中实现持久状态、协调并发与 WebSocket 会话。 | [142.1K](https://skills.sh/cloudflare/skills/durable-objects) |
| [github-actions-templates](https://github.com/wshobson/agents/blob/main/plugins/cicd-automation/skills/github-actions-templates/SKILL.md) | `wshobson/agents` | 为 GitHub Actions 编写自动测试、构建和部署流程，复用常见 CI/CD 模板。 | [18.8K](https://skills.sh/wshobson/agents/github-actions-templates) |
| [terraform-module-library](https://github.com/wshobson/agents/blob/main/plugins/cloud-infrastructure/skills/terraform-module-library/SKILL.md) | `wshobson/agents` | 构建可复用的 Terraform 模块，为不同环境统一输入、输出和验证。 | [16.5K](https://skills.sh/wshobson/agents/terraform-module-library) |
| [grafana-dashboards](https://github.com/wshobson/agents/blob/main/plugins/observability-monitoring/skills/grafana-dashboards/SKILL.md) | `wshobson/agents` | 把服务延迟、错误率和资源用量组织成 Grafana 监控仪表盘。 | [14.1K](https://skills.sh/wshobson/agents/grafana-dashboards) |
| [docker-patterns](https://github.com/affaan-m/ECC/blob/main/skills/docker-patterns/SKILL.md) | `affaan-m/ECC` | 为本地开发和部署组织 Docker 镜像、Compose 服务、网络和数据卷。 | [9.3K](https://skills.sh/affaan-m/ecc/docker-patterns) |

## 安全与依赖审计

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [differential-review](https://github.com/trailofbits/skills/blob/main/plugins/differential-review/skills/differential-review/SKILL.md) | `trailofbits/skills` | 从 Git 变更入手检查安全回归，补充上下文和修复建议。 | [12.1K](https://skills.sh/trailofbits/skills/differential-review) |
| [supply-chain-risk-auditor](https://github.com/trailofbits/skills/blob/main/plugins/supply-chain-risk-auditor/skills/supply-chain-risk-auditor/SKILL.md) | `trailofbits/skills` | 核对依赖版本、维护状态和已知风险，确定升级或替换的优先级。 | [10.5K](https://skills.sh/trailofbits/skills/supply-chain-risk-auditor) |
| [secure-workflow-guide](https://github.com/trailofbits/skills/blob/main/plugins/building-secure-contracts/skills/secure-workflow-guide/SKILL.md) | `trailofbits/skills` | 为智能合约组织静态检查、升级策略审查与常见安全验证。 | [8.5K](https://skills.sh/trailofbits/skills/secure-workflow-guide) |
| [c-review](https://github.com/trailofbits/skills/blob/main/plugins/c-review/skills/c-review/SKILL.md) | `trailofbits/skills` | 系统检查 C/C++ 代码中的内存错误、整数溢出、竞争条件等安全缺陷。 | [4.9K](https://skills.sh/trailofbits/skills/c-review) |
| [rust-review](https://github.com/trailofbits/skills/blob/main/plugins/rust-review/skills/rust-review/SKILL.md) | `trailofbits/skills` | 审查 Rust 项目的内存安全、unsafe 边界、并发和 FFI。 | [3.4K](https://skills.sh/trailofbits/skills/rust-review) |

## 大模型应用与智能体

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [find-skills](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md) | `vercel-labs/skills` | 根据任务查找可安装的 Agent Skill，定位候选来源和安装入口。 | [4.6M](https://skills.sh/vercel-labs/skills/find-skills) |
| [microsoft-foundry](https://github.com/microsoft/azure-skills/blob/main/skills/microsoft-foundry/SKILL.md) | `microsoft/azure-skills` | 在 Microsoft Foundry 上查找模型并开展部署、调用与评测。 | [797.4K](https://skills.sh/microsoft/azure-skills/microsoft-foundry) |
| [google-agents-cli-adk-code](https://github.com/google/agents-cli/blob/main/skills/google-agents-cli-adk-code/SKILL.md) | `google/agents-cli` | 使用 Google ADK 编写 Agent、接入工具并在本地运行。 | [606.6K](https://skills.sh/google/agents-cli/google-agents-cli-adk-code) |
| [google-agents-cli-eval](https://github.com/google/agents-cli/blob/main/skills/google-agents-cli-eval/SKILL.md) | `google/agents-cli` | 通过 Google Agents CLI 设置评测数据和指标，并分析 Agent 运行表现。 | [601.6K](https://skills.sh/google/agents-cli/google-agents-cli-eval) |
| [skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) | `anthropics/skills` | 编写、评测和迭代自己的 Skill，调整触发描述并对比实际效果。 | [447.5K](https://skills.sh/anthropics/skills/skill-creator) |
| [mcp-builder](https://github.com/anthropics/skills/blob/main/skills/mcp-builder/SKILL.md) | `anthropics/skills` | 将外部服务封装成 MCP 工具，设计工具接口并编写验证用例。 | [150.7K](https://skills.sh/anthropics/skills/mcp-builder) |
| [claude-api](https://github.com/anthropics/skills/blob/main/skills/claude-api/SKILL.md) | `anthropics/skills` | 为 Claude API 项目选择 SDK 和调用方式，涵盖工具调用与流式响应。 | [85.7K](https://skills.sh/anthropics/skills/claude-api) |
| [prompt-engineering-patterns](https://github.com/wshobson/agents/blob/main/plugins/llm-application-dev/skills/prompt-engineering-patterns/SKILL.md) | `wshobson/agents` | 为复杂模型调用设计少样本示例、结构化输出和可维护的提示模板。 | [25.2K](https://skills.sh/wshobson/agents/prompt-engineering-patterns) |
| [rag-implementation](https://github.com/wshobson/agents/blob/main/plugins/llm-application-dev/skills/rag-implementation/SKILL.md) | `wshobson/agents` | 搭建由文档处理、向量检索和生成组成的 RAG 流程。 | [15.1K](https://skills.sh/wshobson/agents/rag-implementation) |
| [langchain-build-agent](https://github.com/langchain-ai/langchain-skills/blob/main/skills/langchain-build-agent/SKILL.md) | `langchain-ai/langchain-skills` | 用 LangChain、LangGraph 或 Deep Agents 构建和调试 Agent 应用。 | [837](https://skills.sh/langchain-ai/langchain-skills/langchain-build-agent) |
| [langchain-eval-engineering](https://github.com/langchain-ai/langchain-skills/blob/main/skills/langchain-eval-engineering/SKILL.md) | `langchain-ai/langchain-skills` | 从 Agent 代码或运行轨迹提炼任务规格，构建和审查可复跑的 Harbor 评测。 | [681](https://skills.sh/langchain-ai/langchain-skills/langchain-eval-engineering) |

## 机器学习与模型训练

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [huggingface-datasets](https://github.com/huggingface/skills/blob/main/skills/huggingface-datasets/SKILL.md) | `huggingface/skills` | 查看 Hugging Face 数据集的样本、分片和统计，并按条件筛选数据。 | [2.9K](https://skills.sh/huggingface/skills/huggingface-datasets) |
| [huggingface-gradio](https://github.com/huggingface/skills/blob/main/skills/huggingface-gradio/SKILL.md) | `huggingface/skills` | 用 Gradio 快速制作交互式模型演示和 Python 应用界面。 | [2.6K](https://skills.sh/huggingface/skills/huggingface-gradio) |
| [scikit-learn](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scikit-learn/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 用 scikit-learn 做预处理、流水线、交叉验证和传统机器学习评估。 | [2.6K](https://skills.sh/k-dense-ai/scientific-agent-skills/scikit-learn) |
| [pytorch-lightning](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/pytorch-lightning/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 组织深度学习的训练循环、日志、检查点和分布式配置。 | [2.4K](https://skills.sh/k-dense-ai/scientific-agent-skills/pytorch-lightning) |
| [huggingface-vision-trainer](https://github.com/huggingface/skills/blob/main/skills/huggingface-vision-trainer/SKILL.md) | `huggingface/skills` | 微调支持的视觉模型，覆盖目标检测、图像分类和分割。 | [2.2K](https://skills.sh/huggingface/skills/huggingface-vision-trainer) |
| [huggingface-trackio](https://github.com/huggingface/skills/blob/main/skills/huggingface-trackio/SKILL.md) | `huggingface/skills` | 记录训练配置、指标和曲线，对比不同实验的表现。 | [2.1K](https://skills.sh/huggingface/skills/huggingface-trackio) |
| [train-sentence-transformers](https://github.com/huggingface/skills/blob/main/skills/train-sentence-transformers/SKILL.md) | `huggingface/skills` | 训练用于向量检索、相似度计算和重排序的嵌入模型或重排模型。 | [1.8K](https://skills.sh/huggingface/skills/train-sentence-transformers) |
| [trl-training](https://github.com/huggingface/skills/blob/main/skills/trl-training/SKILL.md) | `huggingface/skills` | 用 Hugging Face TRL 配置和运行语言模型微调，检查训练产物。 | [1.2K](https://skills.sh/huggingface/skills/trl-training) |
| [hf-mem](https://github.com/huggingface/skills/blob/main/skills/hf-mem/SKILL.md) | `huggingface/skills` | 在下载模型前估算权重、KV 缓存和其他运行开销所需的显存。 | [1.1K](https://skills.sh/huggingface/skills/hf-mem) |

## 模型推理与部署

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [transformers-js](https://github.com/huggingface/skills/blob/main/skills/transformers-js/SKILL.md) | `huggingface/skills` | 用 JavaScript 或 TypeScript 在浏览器和 Node.js 里运行文本、视觉和音频模型。 | [2.4K](https://skills.sh/huggingface/skills/transformers-js) |
| [serving-llms-vllm](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/12-inference-serving/vllm/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 用 vLLM 部署支持并发请求的推理 API，并调整批处理、显存占用和吞吐量。 | [1.3K](https://skills.sh/orchestra-research/ai-research-skills/serving-llms-vllm) |
| [huggingface-spaces](https://github.com/huggingface/skills/blob/main/skills/huggingface-spaces/SKILL.md) | `huggingface/skills` | 打包、部署和调试 Hugging Face Spaces 上的 Gradio、Docker 或静态应用。 | [1.3K](https://skills.sh/huggingface/skills/huggingface-spaces) |
| [llama-cpp](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/12-inference-serving/llama-cpp/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 在 CPU、Apple Silicon 或消费级 GPU 上运行 GGUF 模型，适合单机与边缘推理。 | [1.2K](https://skills.sh/orchestra-research/ai-research-skills/llama-cpp) |
| [tensorrt-llm](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/12-inference-serving/tensorrt-llm/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 用 NVIDIA TensorRT-LLM 优化 GPU 推理，处理量化、批处理和多卡部署。 | [1.2K](https://skills.sh/orchestra-research/ai-research-skills/tensorrt-llm) |

## 数据工程与科研

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/literature-review/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 按研究问题搜索、筛选和综合文献，记录检索条件与引用来源。 | [2.8K](https://skills.sh/k-dense-ai/scientific-agent-skills/literature-review) |
| [matplotlib](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/matplotlib/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 用 Matplotlib 绘制统计图、组织多子图并控制导出格式。 | [2.6K](https://skills.sh/k-dense-ai/scientific-agent-skills/matplotlib) |
| [citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/citation-management/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 核对论文、DOI 和书目信息，整理项目所需的参考文献。 | [2.6K](https://skills.sh/k-dense-ai/scientific-agent-skills/citation-management) |
| [exploratory-data-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/exploratory-data-analysis/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 对支持的文件格式检查数据结构、缺失值、分布和异常，并整理可复核的结果。 | [2.5K](https://skills.sh/k-dense-ai/scientific-agent-skills/exploratory-data-analysis) |
| [huggingface-papers](https://github.com/huggingface/skills/blob/main/skills/huggingface-papers/SKILL.md) | `huggingface/skills` | 查看 Hugging Face 论文页面及相关模型、数据集和项目链接。 | [2.5K](https://skills.sh/huggingface/skills/huggingface-papers) |
| [using-dbt-for-analytics-engineering](https://github.com/dbt-labs/dbt-agent-skills/blob/main/skills/dbt/skills/using-dbt-for-analytics-engineering/SKILL.md) | `dbt-labs/dbt-agent-skills` | 用 dbt 构建和维护分析数据模型，补齐数据测试和文档。 | [1.2K](https://skills.sh/dbt-labs/dbt-agent-skills/using-dbt-for-analytics-engineering) |
| [building-dbt-semantic-layer](https://github.com/dbt-labs/dbt-agent-skills/blob/main/skills/dbt/skills/building-dbt-semantic-layer/SKILL.md) | `dbt-labs/dbt-agent-skills` | 把业务维度和指标写入 dbt 语义层，供不同报表和查询复用。 | [1.1K](https://skills.sh/dbt-labs/dbt-agent-skills/building-dbt-semantic-layer) |

## 文档与知识管理

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [teach](https://github.com/mattpocock/skills/blob/main/skills/productivity/teach/SKILL.md) | `mattpocock/skills` | 按学习者当前水平拆解概念，通过提问和小练习验证理解。 | [1.0M](https://skills.sh/mattpocock/skills/teach) |
| [pptx](https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md) | `anthropics/skills` | 生成或调整 PowerPoint 幻灯片，检查版式与视觉布局。 | [268.0K](https://skills.sh/anthropics/skills/pptx) |
| [pdf](https://github.com/anthropics/skills/blob/main/skills/pdf/SKILL.md) | `anthropics/skills` | 提取 PDF 文本和表格，或合并、拆分、填充 PDF 文件。 | [241.5K](https://skills.sh/anthropics/skills/pdf) |
| [docx](https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md) | `anthropics/skills` | 创建和编辑 Word 文档，处理排版、评论和修订。 | [229.7K](https://skills.sh/anthropics/skills/docx) |
| [xlsx](https://github.com/anthropics/skills/blob/main/skills/xlsx/SKILL.md) | `anthropics/skills` | 创建和编辑电子表格，处理数据、公式与格式。 | [209.6K](https://skills.sh/anthropics/skills/xlsx) |
| [doc-coauthoring](https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md) | `anthropics/skills` | 和作者一起收集背景、调整结构，再检查读者能否仅凭文档理解内容。 | [108.4K](https://skills.sh/anthropics/skills/doc-coauthoring) |
| [obsidian-markdown](https://github.com/obsidianmd/obsidian-skills/blob/main/plugins/obsidian/skills/obsidian-markdown/SKILL.md) | `obsidianmd/obsidian-skills` | 编辑 Obsidian 笔记中的双链、嵌入、属性和提示框。 | [101.2K](https://skills.sh/obsidianmd/obsidian-skills/obsidian-markdown) |
| [obsidian-bases](https://github.com/obsidianmd/obsidian-skills/blob/main/plugins/obsidian/skills/obsidian-bases/SKILL.md) | `obsidianmd/obsidian-skills` | 为 Obsidian 笔记创建可筛选、排序和计算的数据库视图。 | [86.6K](https://skills.sh/obsidianmd/obsidian-skills/obsidian-bases) |
| [defuddle](https://github.com/obsidianmd/obsidian-skills/blob/main/plugins/obsidian/skills/defuddle/SKILL.md) | `obsidianmd/obsidian-skills` | 从网页提取正文和元数据，生成适合阅读或做笔记的 Markdown。 | [80.5K](https://skills.sh/obsidianmd/obsidian-skills/defuddle) |

## 办公协作与浏览器自动化

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [agent-browser](https://github.com/vercel-labs/agent-browser/blob/main/skills/agent-browser/SKILL.md) | `vercel-labs/agent-browser` | 通过浏览器快照和命令处理网页交互，适合表单与重复工作。 | [1.8M](https://skills.sh/vercel-labs/agent-browser/agent-browser) |
| [lark-doc](https://github.com/larksuite/cli/blob/main/skills/lark-doc/SKILL.md) | `larksuite/cli` | 读取、创建和更新飞书云文档，处理文档里的图片与附件。 | [507.8K](https://skills.sh/larksuite/cli/lark-doc) |
| [lark-base](https://github.com/larksuite/cli/blob/main/skills/lark-base/SKILL.md) | `larksuite/cli` | 在飞书多维表格中配置字段和视图、管理记录并汇总数据。 | [504.8K](https://skills.sh/larksuite/cli/lark-base) |
| [lark-calendar](https://github.com/larksuite/cli/blob/main/skills/lark-calendar/SKILL.md) | `larksuite/cli` | 查询飞书日程与忙闲信息，安排会议或预订会议室。 | [497.4K](https://skills.sh/larksuite/cli/lark-calendar) |
| [lark-workflow-meeting-summary](https://github.com/larksuite/cli/blob/main/skills/lark-workflow-meeting-summary/SKILL.md) | `larksuite/cli` | 汇总一段时间内的飞书会议纪要，提炼决定和待办。 | [494.0K](https://skills.sh/larksuite/cli/lark-workflow-meeting-summary) |
| [gws-gmail](https://github.com/googleworkspace/cli/blob/main/skills/gws-gmail/SKILL.md) | `googleworkspace/cli` | 用 Google Workspace CLI 搜索、查阅、发送或整理 Gmail 邮件。 | [87.7K](https://skills.sh/googleworkspace/cli/gws-gmail) |
| [gws-drive](https://github.com/googleworkspace/cli/blob/main/skills/gws-drive/SKILL.md) | `googleworkspace/cli` | 通过 CLI 搜索并管理 Google Drive 文件、文件夹和共享云端硬盘。 | [79.6K](https://skills.sh/googleworkspace/cli/gws-drive) |
| [gws-calendar](https://github.com/googleworkspace/cli/blob/main/skills/gws-calendar/SKILL.md) | `googleworkspace/cli` | 查阅 Google 日历日程和忙闲信息，管理会议活动。 | [65.8K](https://skills.sh/googleworkspace/cli/gws-calendar) |
| [gws-sheets](https://github.com/googleworkspace/cli/blob/main/skills/gws-sheets/SKILL.md) | `googleworkspace/cli` | 读取和写入 Google Sheets 的表格范围，适合脚本化表格工作。 | [63.6K](https://skills.sh/googleworkspace/cli/gws-sheets) |

## 客户支持与知识库

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [ticket-triage](https://github.com/anthropics/knowledge-work-plugins/blob/main/customer-support/skills/ticket-triage/SKILL.md) | `anthropics/knowledge-work-plugins` | 按影响范围和紧急程度对客服工单分类、排序，并推荐负责团队。 | [3.2K](https://skills.sh/anthropics/knowledge-work-plugins/ticket-triage) |
| [kb-article](https://github.com/anthropics/knowledge-work-plugins/blob/main/customer-support/skills/kb-article/SKILL.md) | `anthropics/knowledge-work-plugins` | 把已经解决的问题整理成知识库文章，写清症状、解决步骤和如何确认恢复。 | [3.1K](https://skills.sh/anthropics/knowledge-work-plugins/kb-article) |
| [draft-response](https://github.com/anthropics/knowledge-work-plugins/blob/main/customer-support/skills/draft-response/SKILL.md) | `anthropics/knowledge-work-plugins` | 根据客户问题、服务状态和受众拟一份可审核的回复。 | [3.0K](https://skills.sh/anthropics/knowledge-work-plugins/draft-response) |

## 内容营销与增长

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [copywriting](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/SKILL.md) | `coreyhaines31/marketingskills` | 为首页、落地页和产品介绍撰写清晰的价值主张与行动按钮文案。 | [273.6K](https://skills.sh/coreyhaines31/marketingskills/copywriting) |
| [seo-audit](https://github.com/coreyhaines31/marketingskills/blob/main/skills/seo-audit/SKILL.md) | `coreyhaines31/marketingskills` | 检查网站可抓取性、索引、页面结构和搜索表现，列出改进项。 | [272.0K](https://skills.sh/coreyhaines31/marketingskills/seo-audit) |
| [content-strategy](https://github.com/coreyhaines31/marketingskills/blob/main/skills/content-strategy/SKILL.md) | `coreyhaines31/marketingskills` | 根据受众的问题和搜索意图选择内容主题，排定发布优先级。 | [191.5K](https://skills.sh/coreyhaines31/marketingskills/content-strategy) |
| [ai-seo](https://github.com/coreyhaines31/marketingskills/blob/main/skills/ai-seo/SKILL.md) | `coreyhaines31/marketingskills` | 优化内容结构、来源引用和可发现性，帮助页面进入 AI 搜索答案。 | [179.0K](https://skills.sh/coreyhaines31/marketingskills/ai-seo) |
| [programmatic-seo](https://github.com/coreyhaines31/marketingskills/blob/main/skills/programmatic-seo/SKILL.md) | `coreyhaines31/marketingskills` | 用数据驱动的模板构建一组搜索落地页，控制重复度和内容质量。 | [172.6K](https://skills.sh/coreyhaines31/marketingskills/programmatic-seo) |
| [customer-research](https://github.com/coreyhaines31/marketingskills/blob/main/skills/customer-research/SKILL.md) | `coreyhaines31/marketingskills` | 把访谈、评论与反馈整理为客户需求、购买阻碍和可验证的洞察。 | [138.0K](https://skills.sh/coreyhaines31/marketingskills/customer-research) |
| [cro](https://github.com/coreyhaines31/marketingskills/blob/main/skills/cro/SKILL.md) | `coreyhaines31/marketingskills` | 检查页面或转化漏斗中的阻碍，为可验证的改动提出假设。 | [117.3K](https://skills.sh/coreyhaines31/marketingskills/cro) |
| [analytics](https://github.com/coreyhaines31/marketingskills/blob/main/skills/analytics/SKILL.md) | `coreyhaines31/marketingskills` | 设计和审查事件追踪、营销归因与关键转化指标。 | [106.6K](https://skills.sh/coreyhaines31/marketingskills/analytics) |
| [emails](https://github.com/coreyhaines31/marketingskills/blob/main/skills/emails/SKILL.md) | `coreyhaines31/marketingskills` | 围绕注册、激活和留存设计邮件序列、触发条件与文案。 | [99.5K](https://skills.sh/coreyhaines31/marketingskills/emails) |

## 图像与音视频制作

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [hyperframes](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md) | `heygen-com/hyperframes` | 用 HTML 和时间线制作可复现的视频画面与动画。 | [1.7M](https://skills.sh/heygen-com/hyperframes/hyperframes) |
| [remotion-best-practices](https://github.com/remotion-dev/skills/blob/main/skills/remotion-best-practices/SKILL.md) | `remotion-dev/skills` | 按任务查阅 Remotion 的构图、动画、字幕、素材和渲染指引。 | [965.6K](https://skills.sh/remotion-dev/skills/remotion-best-practices) |
| [remotion-captions](https://github.com/remotion-dev/skills/blob/main/skills/remotion-captions/SKILL.md) | `remotion-dev/skills` | 生成或导入字幕数据，设计字幕分段、样式与时间对齐。 | [472.7K](https://skills.sh/remotion-dev/skills/remotion-captions) |
| [algorithmic-art](https://github.com/anthropics/skills/blob/main/skills/algorithmic-art/SKILL.md) | `anthropics/skills` | 用 p5.js 和可控随机种子生成可交互的算法艺术。 | [101.8K](https://skills.sh/anthropics/skills/algorithmic-art) |
| [text-to-speech](https://github.com/elevenlabs/skills/blob/main/text-to-speech/SKILL.md) | `elevenlabs/skills` | 用 ElevenLabs 将脚本转换成可调语音，适合旁白、演示和有声内容。 | [26.4K](https://skills.sh/elevenlabs/skills/text-to-speech) |
| [sound-effects](https://github.com/elevenlabs/skills/blob/main/sound-effects/SKILL.md) | `elevenlabs/skills` | 根据文本描述生成音效，补充视频、游戏或音频制作的素材。 | [20.0K](https://skills.sh/elevenlabs/skills/sound-effects) |
| [speech-to-text](https://github.com/elevenlabs/skills/blob/main/speech-to-text/SKILL.md) | `elevenlabs/skills` | 把音视频语音转成带时间戳的文本，便于转写、搜索与制作字幕。 | [18.9K](https://skills.sh/elevenlabs/skills/speech-to-text) |
| [generate-image](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/generate-image/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 经 OpenRouter 调用图像模型生成或编辑图片，适合准备插图与创意素材。 | [2.3K](https://skills.sh/k-dense-ai/scientific-agent-skills/generate-image) |

## 游戏开发

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [godot-gdscript-patterns](https://github.com/wshobson/agents/blob/main/plugins/game-development/skills/godot-gdscript-patterns/SKILL.md) | `wshobson/agents` | 用 Godot 4 和 GDScript 组织场景、信号、状态机与游戏逻辑。 | [19.3K](https://skills.sh/wshobson/agents/godot-gdscript-patterns) |
| [unity-ecs-patterns](https://github.com/wshobson/agents/blob/main/plugins/game-development/skills/unity-ecs-patterns/SKILL.md) | `wshobson/agents` | 利用 Unity ECS、Jobs 和 Burst 组织大量实体的更新逻辑。 | [12.9K](https://skills.sh/wshobson/agents/unity-ecs-patterns) |

## 文档写作与编辑

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [internal-comms](https://github.com/anthropics/skills/blob/main/skills/internal-comms/SKILL.md) | `anthropics/skills` | 按模板起草团队动态、项目更新、FAQ 和其他组织沟通文稿。 | [91.5K](https://skills.sh/anthropics/skills/internal-comms) |
| [gws-docs](https://github.com/googleworkspace/cli/blob/main/skills/gws-docs/SKILL.md) | `googleworkspace/cli` | 通过 Google Workspace CLI 读取、新建或批量编辑 Google Docs 文档。 | [62.0K](https://skills.sh/googleworkspace/cli/gws-docs) |
| [humanizer-zh](https://github.com/op7418/Humanizer-zh/blob/main/SKILL.md) | `op7418/Humanizer-zh` | 在保留事实、语气和论证边界的前提下，润色中文草稿中的套话与冗余。 | [61.3K](https://skills.sh/op7418/humanizer-zh/humanizer-zh) |
| [baoyu-format-markdown](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-format-markdown/SKILL.md) | `JimLiu/baoyu-skills` | 整理文章摘要、标题层级、列表与代码块，另存排版后的 Markdown。 | [28.9K](https://skills.sh/jimliu/baoyu-skills/baoyu-format-markdown) |
| [humanizer](https://github.com/blader/humanizer/blob/main/SKILL.md) | `blader/humanizer` | 编辑英文草稿，清理空泛赞美、重复和机械句式，同时保留原意。 | [15.2K](https://skills.sh/blader/humanizer/humanizer) |
| [documentation](https://github.com/anthropics/knowledge-work-plugins/blob/main/engineering/skills/documentation/SKILL.md) | `anthropics/knowledge-work-plugins` | 起草或更新 README、API 文档、入门指南和操作手册。 | [11.0K](https://skills.sh/anthropics/knowledge-work-plugins/documentation) |
| [document-to-action-items](https://github.com/NousResearch/hermes-agent/blob/main/skills/productivity/document-to-action-items/SKILL.md) | `NousResearch/hermes-agent` | 从文档提取任务、截止时间与待履行的约定，保留可回查的出处。 | [191](https://skills.sh/nousresearch/hermes-agent/document-to-action-items) |

## 视频策划与剪辑

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [baoyu-youtube-transcript](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-youtube-transcript/SKILL.md) | `JimLiu/baoyu-skills` | 按 YouTube 视频链接提取字幕和封面，整理多语言文本与章节。 | [23.6K](https://skills.sh/jimliu/baoyu-skills/baoyu-youtube-transcript) |
| [video-use](https://github.com/browser-use/video-use/blob/main/SKILL.md) | `browser-use/video-use` | 通过对话订立剪辑方案并处理转写、裁切、叠加动画与字幕。 | [7.4K](https://skills.sh/browser-use/video-use/video-use) |
| [short-editing](https://github.com/Melvynx/video-agent-skills/blob/main/skills/short-editing/SKILL.md) | `Melvynx/video-agent-skills` | 把一段原始录制剪成短片，处理静音、字幕和竖屏安全区。 | [3.2K](https://skills.sh/melvynx/video-agent-skills/short-editing) |
| [scenario-seedance-storyboard](https://github.com/scenario-labs/skills/blob/main/skills/scenario-seedance-storyboard/SKILL.md) | `scenario-labs/skills` | 为 Seedance 写带时间码的分镜和角色动作安排，检查跨镜头的动作连续性。 | [1.2K](https://skills.sh/scenario-labs/skills/scenario-seedance-storyboard) |
| [scenario-video-color-grade](https://github.com/scenario-labs/skills/blob/main/skills/scenario-video-color-grade/SKILL.md) | `scenario-labs/skills` | 为现有素材做确定性的调色与校正，对照前后效果并导出 LUT。 | [924](https://skills.sh/scenario-labs/skills/scenario-video-color-grade) |
| [analyze-video-editing](https://github.com/gitethanwoo/video-editing/blob/main/skills/analyze-video-editing/SKILL.md) | `gitethanwoo/video-editing` | 把镜头、台词、音乐和剪辑节奏整理成可按时间码复核的分析。 | [385](https://skills.sh/gitethanwoo/video-editing/analyze-video-editing) |
| [manim-video](https://github.com/browser-use/video-use/blob/main/skills/manim-video/SKILL.md) | `browser-use/video-use` | 用 Manim 编排讲解动画的叙事、场景和过渡，适合数学与科普视频。 | [256](https://skills.sh/browser-use/video-use/manim-video) |
| [video-interaction-mapper](https://github.com/figma/mcp-server-guide/blob/main/workflow-skills/video-interaction-mapper/SKILL.md) | `figma/mcp-server-guide` | 把界面录屏拆成关键步骤，在 Figma 中生成带注释的交互故事板。 | [59](https://skills.sh/figma/mcp-server-guide/video-interaction-mapper) |

## 品牌设计与图像创作

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [baoyu-infographic](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-infographic/SKILL.md) | `JimLiu/baoyu-skills` | 按内容信息层级选择布局和风格，将要点整理成信息图。 | [34.1K](https://skills.sh/jimliu/baoyu-skills/baoyu-infographic) |
| [baoyu-cover-image](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-cover-image/SKILL.md) | `JimLiu/baoyu-skills` | 为文章制作封面，自选配色、画面风格、文字和画幅。 | [33.1K](https://skills.sh/jimliu/baoyu-skills/baoyu-cover-image) |
| [baoyu-article-illustrator](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-article-illustrator/SKILL.md) | `JimLiu/baoyu-skills` | 分析文章结构，找出适合插图的位置并生成风格统一的配图。 | [32.9K](https://skills.sh/jimliu/baoyu-skills/baoyu-article-illustrator) |
| [baoyu-xhs-images](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-xhs-images/SKILL.md) | `JimLiu/baoyu-skills` | 把一篇稿件拆成多张信息卡，生成适合小红书等平台的图文素材。 | [32.3K](https://skills.sh/jimliu/baoyu-skills/baoyu-xhs-images) |
| [scenario-image-editing](https://github.com/scenario-labs/skills/blob/main/skills/scenario-image-editing/SKILL.md) | `scenario-labs/skills` | 对图像做扩图、重构裁切、调色、分层和去背景。 | [1.4K](https://skills.sh/scenario-labs/skills/scenario-image-editing) |
| [scenario-brand-kit](https://github.com/scenario-labs/skills/blob/main/skills/scenario-brand-kit/SKILL.md) | `scenario-labs/skills` | 整理品牌标识、配色和字体，校对多个变体及其应用。 | [1.2K](https://skills.sh/scenario-labs/skills/scenario-brand-kit) |
| [scenario-product-shots](https://github.com/scenario-labs/skills/blob/main/skills/scenario-product-shots/SKILL.md) | `scenario-labs/skills` | 根据产品原图设计白底图或场景图，复核包装与标签细节。 | [1.2K](https://skills.sh/scenario-labs/skills/scenario-product-shots) |
| [canva-resize-for-social-media](https://github.com/canva-sdks/canva-skills/blob/main/plugins/canva/skills/canva-resize-for-social-media/SKILL.md) | `canva-sdks/canva-skills` | 从同一 Canva 设计派生适合不同社交平台和版位的可编辑尺寸。 | [451](https://skills.sh/canva-sdks/canva-skills/canva-resize-for-social-media) |
| [scenario-comic-creator](https://github.com/scenario-labs/skills/blob/main/skills/scenario-comic-creator/SKILL.md) | `scenario-labs/skills` | 从故事大纲、角色设定和分格逐步制作漫画，逐页审阅后导出。 | [440](https://skills.sh/scenario-labs/skills/scenario-comic-creator) |
| [canva-brand-check](https://github.com/canva-sdks/canva-skills/blob/main/plugins/canva/skills/canva-brand-check/SKILL.md) | `canva-sdks/canva-skills` | 把 Canva 成稿与品牌套件对照，检查颜色、字体、标识和语气的一致性。 | [347](https://skills.sh/canva-sdks/canva-skills/canva-brand-check) |
| [canva-create-flyer](https://github.com/canva-sdks/canva-skills/blob/main/plugins/canva/skills/canva-create-flyer/SKILL.md) | `canva-sdks/canva-skills` | 根据文案和素材制作可编辑的活动传单，按纸张尺寸和方向检查印刷版式。 | [12](https://skills.sh/canva-sdks/canva-skills) |

## 界面原型与设计系统

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [impeccable](https://github.com/pbakaus/impeccable/blob/main/.claude/skills/impeccable/SKILL.md) | `pbakaus/impeccable` | 审阅并迭代现有网页的排版、色彩、交互和响应式布局。 | [450.0K](https://skills.sh/pbakaus/impeccable/impeccable) |
| [accessibility](https://github.com/addyosmani/web-quality-skills/blob/main/skills/accessibility/SKILL.md) | `addyosmani/web-quality-skills` | 按 WCAG 2.2 审查网页的键盘操作、焦点顺序、颜色对比和读屏体验。 | [76.4K](https://skills.sh/addyosmani/web-quality-skills/accessibility) |
| [design-md](https://github.com/google-labs-code/stitch-skills/blob/main/plugins/stitch-utilities/skills/design-md/SKILL.md) | `google-labs-code/stitch-skills` | 从 Stitch 项目整理设计系统，把排版、配色和布局规则写入 DESIGN.md。 | [68.5K](https://skills.sh/google-labs-code/stitch-skills/design-md) |
| [figma-use](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-use/SKILL.md) | `figma/mcp-server-guide` | 通过 Figma MCP 检查和编辑画布中的布局、图层、变量与组件。 | [10.7K](https://skills.sh/figma/mcp-server-guide/figma-use) |
| [figma-generate-design](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-generate-design/SKILL.md) | `figma/mcp-server-guide` | 复用已发布的组件、变量和样式，在 Figma 中新建或更新完整页面。 | [7.0K](https://skills.sh/figma/mcp-server-guide/figma-generate-design) |
| [figma-generate-library](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-generate-library/SKILL.md) | `figma/mcp-server-guide` | 创建 Figma 组件库，建立颜色与间距变量、组件变体和令牌绑定。 | [5.1K](https://skills.sh/figma/mcp-server-guide/figma-generate-library) |
| [figma-design-to-code](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-design-to-code/SKILL.md) | `figma/mcp-server-guide` | 读取 Figma 设计上下文，利用项目的组件和设计令牌实现选中的界面。 | [3.5K](https://skills.sh/figma/mcp-server-guide/figma-design-to-code) |
| [figma-generate-diagram](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-generate-diagram/SKILL.md) | `figma/mcp-server-guide` | 把流程、架构或序列关系制作成 FigJam 可编辑的图表。 | [2.5K](https://skills.sh/figma/mcp-server-guide/figma-generate-diagram) |
| [figma-use-motion](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-use-motion/SKILL.md) | `figma/mcp-server-guide` | 给 Figma 图层添加缓动和关键帧，检查时间线上的动画效果。 | [1.8K](https://skills.sh/figma/mcp-server-guide/figma-use-motion) |

## 演示与专业出版

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [gws-slides](https://github.com/googleworkspace/cli/blob/main/skills/gws-slides/SKILL.md) | `googleworkspace/cli` | 通过 Google Workspace CLI 新建或读取幻灯片，批量编辑页面内容与版式。 | [44.8K](https://skills.sh/googleworkspace/cli/gws-slides) |
| [baoyu-slide-deck](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-slide-deck/SKILL.md) | `JimLiu/baoyu-skills` | 编排演示大纲和视觉风格，再逐页生成幻灯片图像。 | [32.3K](https://skills.sh/jimliu/baoyu-skills/baoyu-slide-deck) |
| [md-to-office](https://github.com/claude-office-skills/skills/blob/main/md-to-office/SKILL.md) | `claude-office-skills/skills` | 用 Pandoc 把 Markdown 转成 Word、PowerPoint 或 PDF，并套用指定模板。 | [4.6K](https://skills.sh/claude-office-skills/skills/md-to-office) |
| [typst-paper](https://github.com/bahayonghang/academic-writing-skills/blob/main/academic-writing-skills/typst-paper/SKILL.md) | `bahayonghang/academic-writing-skills` | 检查 Typst 论文的编译、投稿版式与参考文献，协助中英文润色。 | [1.7K](https://skills.sh/bahayonghang/academic-writing-skills/typst-paper) |
| [review-presentation](https://github.com/pamelafox/presentation-skills/blob/main/skills/review-presentation/SKILL.md) | `pamelafox/presentation-skills` | 逐页核对演示文稿中的事实、示例和技术表述。 | [216](https://skills.sh/pamelafox/presentation-skills/review-presentation) |
| [make-revealjs-presentation](https://github.com/pamelafox/presentation-skills/blob/main/skills/make-revealjs-presentation/SKILL.md) | `pamelafox/presentation-skills` | 按内容提纲和模板制作基于 Reveal.js 的网页演示。 | [181](https://skills.sh/pamelafox/presentation-skills/make-revealjs-presentation) |
| [outline-slides](https://github.com/pamelafox/presentation-skills/blob/main/skills/outline-slides/SKILL.md) | `pamelafox/presentation-skills` | 读取已有幻灯片图片，按页生成编号提纲和一句话摘要。 | [163](https://skills.sh/pamelafox/presentation-skills/outline-slides) |
| [book-converter](https://github.com/bmad-labs/skills/blob/main/skills/book-converter/SKILL.md) | `bmad-labs/skills` | 用 Pandoc 从 EPUB 提取文本，逐章整理 Markdown 的段落、标题和目录。 | [151](https://skills.sh/bmad-labs/skills/book-converter) |

## 配乐与音频后期

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [music](https://github.com/elevenlabs/skills/blob/main/music/SKILL.md) | `elevenlabs/skills` | 根据时长、曲风和段落编排生成音乐或背景配乐。 | [18.5K](https://skills.sh/elevenlabs/skills/music) |
| [voice-isolator](https://github.com/elevenlabs/skills/blob/main/voice-isolator/SKILL.md) | `elevenlabs/skills` | 从混有环境声或音乐的录音提取人声，给后续剪辑和转写准备素材。 | [13.1K](https://skills.sh/elevenlabs/skills/voice-isolator) |
| [dubbing](https://github.com/elevenlabs/skills/blob/main/dubbing/SKILL.md) | `elevenlabs/skills` | 为音频或视频制作多语言配音，逐段校订原文、译文和时间轴。 | [10.1K](https://skills.sh/elevenlabs/skills/dubbing) |
| [scenario-seedance-music-video](https://github.com/scenario-labs/skills/blob/main/skills/scenario-seedance-music-video/SKILL.md) | `scenario-labs/skills` | 把歌曲拆成按节拍同步的镜头和歌词段落，再合成为音乐视频。 | [1.2K](https://skills.sh/scenario-labs/skills/scenario-seedance-music-video) |

## 三维建模与角色动画

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [scenario-3d](https://github.com/scenario-labs/skills/blob/main/skills/scenario-3d/SKILL.md) | `scenario-labs/skills` | 从文本或图像生成三维网格，调整材质和拓扑并导出 GLB 或 FBX。 | [1.5K](https://skills.sh/scenario-labs/skills/scenario-3d) |
| [scenario-textures](https://github.com/scenario-labs/skills/blob/main/skills/scenario-textures/SKILL.md) | `scenario-labs/skills` | 生成无缝可平铺的 PBR 纹理，并按目标引擎检查尺寸。 | [1.4K](https://skills.sh/scenario-labs/skills/scenario-textures) |
| [scenario-skyboxes](https://github.com/scenario-labs/skills/blob/main/skills/scenario-skyboxes/SKILL.md) | `scenario-labs/skills` | 制作 360 度全景图和天空盒，检查接缝后导出引擎素材。 | [1.3K](https://skills.sh/scenario-labs/skills/scenario-skyboxes) |
| [blender-modeler](https://github.com/arjun988/blender-skills/blob/main/.claude/skills/blender-modeler/SKILL.md) | `arjun988/blender-skills` | 在 Blender 里搭建模型轮廓，组织集合并用修改器执行非破坏性网格编辑。 | [1.2K](https://skills.sh/arjun988/blender-skills/blender-modeler) |
| [scenario-video-to-motion](https://github.com/scenario-labs/skills/blob/main/skills/scenario-video-to-motion/SKILL.md) | `scenario-labs/skills` | 从视频提取动作，将动作导出或应用到绑定骨骼的角色。 | [839](https://skills.sh/scenario-labs/skills/scenario-video-to-motion) |
| [scenario-blender](https://github.com/scenario-labs/blender-plugin/blob/main/skills/scenario-blender/SKILL.md) | `scenario-labs/blender-plugin` | 通过 Scenario 的本地 Blender 扩展读取当前场景，并为场景生成或放入素材。 | — |

## 小说创作与互动叙事

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [story-init](https://github.com/danjdewhurst/story-skills/blob/main/skills/story-init/SKILL.md) | `danjdewhurst/story-skills` | 用 Markdown 搭建小说设定、人物档案、情节和章节进度，便于长期维护。 | [1.1K](https://skills.sh/danjdewhurst/story-skills/story-init) |
| [chapter-writing](https://github.com/danjdewhurst/story-skills/blob/main/skills/chapter-writing/SKILL.md) | `danjdewhurst/story-skills` | 结合人物和情节资料先列章节提纲，再写正文并更新情节记录。 | [1.1K](https://skills.sh/danjdewhurst/story-skills/chapter-writing) |
| [revision-continuity](https://github.com/danjdewhurst/story-skills/blob/main/skills/revision-continuity/SKILL.md) | `danjdewhurst/story-skills` | 检查修订稿中的人物状态、时间线、伏笔和场景衔接是否一致。 | [1.1K](https://skills.sh/danjdewhurst/story-skills/revision-continuity) |
| [premise-workshop](https://github.com/danjdewhurst/story-skills/blob/main/skills/premise-workshop/SKILL.md) | `danjdewhurst/story-skills` | 把零散的灵感扩展成一句故事梗概，比较主角、冲突和篇幅选择。 | [558](https://skills.sh/danjdewhurst/story-skills/premise-workshop) |
| [interactive-fiction](https://github.com/danjdewhurst/story-skills/blob/main/skills/interactive-fiction/SKILL.md) | `danjdewhurst/story-skills` | 设计互动小说的选项和分支，检查路线是否可达、合流后状态是否一致。 | [518](https://skills.sh/danjdewhurst/story-skills/interactive-fiction) |
| [submission](https://github.com/danjdewhurst/story-skills/blob/main/skills/submission/SKILL.md) | `danjdewhurst/story-skills` | 为完稿准备投稿信、梗概和稿件文件，并用清单记录投稿准备情况。 | [514](https://skills.sh/danjdewhurst/story-skills/submission) |

## 翻译与内容发布

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [baoyu-post-to-wechat](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-post-to-wechat/SKILL.md) | `JimLiu/baoyu-skills` | 经已配置的微信公众号 API 或浏览器流程准备和发布文章或图片内容。 | [35.3K](https://skills.sh/jimliu/baoyu-skills/baoyu-post-to-wechat) |
| [baoyu-markdown-to-html](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-markdown-to-html/SKILL.md) | `JimLiu/baoyu-skills` | 把 Markdown 转成适合公众号排版的 HTML，保留代码高亮、脚注与图表。 | [33.1K](https://skills.sh/jimliu/baoyu-skills/baoyu-markdown-to-html) |
| [baoyu-translate](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-translate/SKILL.md) | `JimLiu/baoyu-skills` | 按目标语言和受众翻译稿件，处理术语、风格与多轮校订。 | [26.5K](https://skills.sh/jimliu/baoyu-skills/baoyu-translate) |
| [baoyu-post-to-weibo](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-post-to-weibo/SKILL.md) | `JimLiu/baoyu-skills` | 经已登录的浏览器发布文字、图片、视频或微博头条文章。 | [22.3K](https://skills.sh/jimliu/baoyu-skills/baoyu-post-to-weibo) |
| [localize](https://github.com/ghaida/intent/blob/main/skills/localize/SKILL.md) | `ghaida/intent` | 检查界面的阅读方向、日期格式、图标含义和文本长度，按目标地区调整设计。 | [2.8K](https://skills.sh/ghaida/intent/localize) |

## 电子表格与数据报告

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [lark-sheets](https://github.com/larksuite/cli/blob/main/skills/lark-sheets/SKILL.md) | `larksuite/cli` | 通过飞书 CLI 编辑电子表格数据、公式、透视表和图表，导入或导出 Excel 与 CSV。 | [501.5K](https://skills.sh/larksuite/cli/lark-sheets) |
| [data-visualization](https://github.com/anthropics/knowledge-work-plugins/blob/main/data/skills/data-visualization/SKILL.md) | `anthropics/knowledge-work-plugins` | 按数据关系选择图表，用 Python 制作静态或交互式图形。 | [15.8K](https://skills.sh/anthropics/knowledge-work-plugins/data-visualization) |
| [build-dashboard](https://github.com/anthropics/knowledge-work-plugins/blob/main/data/skills/build-dashboard/SKILL.md) | `anthropics/knowledge-work-plugins` | 把指标、筛选器和图表组合成可在浏览器打开的交互式仪表盘。 | [10.0K](https://skills.sh/anthropics/knowledge-work-plugins/build-dashboard) |
| [validate-data](https://github.com/anthropics/knowledge-work-plugins/blob/main/data/skills/validate-data/SKILL.md) | `anthropics/knowledge-work-plugins` | 交付报表前复核计算、汇总口径和支持结论的证据。 | [4.2K](https://skills.sh/anthropics/knowledge-work-plugins/validate-data) |
| [audit-xls](https://github.com/anthropics/financial-services/blob/main/plugins/agent-plugins/statement-auditor/skills/audit-xls/SKILL.md) | `anthropics/financial-services` | 审查 Excel 选区、工作表或整个模型，定位公式错误、硬编码和勾稽差异。 | [2.5K](https://skills.sh/anthropics/financial-services/audit-xls) |
| [google-sheets](https://github.com/openai/plugins/blob/main/plugins/google-drive/skills/google-sheets/SKILL.md) | `openai/plugins` | 在已连接的 Google 电子表格中按范围读取或编辑数据、公式与图表。 | — |

## 项目协调与产品运营

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [task-management](https://github.com/anthropics/knowledge-work-plugins/blob/main/productivity/skills/task-management/SKILL.md) | `anthropics/knowledge-work-plugins` | 用共享的 `TASKS.md` 记录待办、完成情况和承诺事项。 | [7.6K](https://skills.sh/anthropics/knowledge-work-plugins/task-management) |
| [user-research](https://github.com/anthropics/knowledge-work-plugins/blob/main/design/skills/user-research/SKILL.md) | `anthropics/knowledge-work-plugins` | 规划用户访谈、问卷或可用性测试，明确要回答的研究问题。 | [4.4K](https://skills.sh/anthropics/knowledge-work-plugins/user-research) |
| [process-optimization](https://github.com/anthropics/knowledge-work-plugins/blob/main/operations/skills/process-optimization/SKILL.md) | `anthropics/knowledge-work-plugins` | 梳理流程步骤、等待时间和交接点，找出导致延误的环节。 | [3.5K](https://skills.sh/anthropics/knowledge-work-plugins/process-optimization) |
| [sprint-planning](https://github.com/anthropics/knowledge-work-plugins/blob/main/product-management/skills/sprint-planning/SKILL.md) | `anthropics/knowledge-work-plugins` | 结合团队容量和工作依赖确定迭代范围与目标。 | [3.4K](https://skills.sh/anthropics/knowledge-work-plugins/sprint-planning) |
| [status-report](https://github.com/anthropics/knowledge-work-plugins/blob/main/operations/skills/status-report/SKILL.md) | `anthropics/knowledge-work-plugins` | 汇总项目进展、指标、风险与待决策事项，生成周期报告。 | [3.4K](https://skills.sh/anthropics/knowledge-work-plugins/status-report) |
| [roadmap-update](https://github.com/anthropics/knowledge-work-plugins/blob/main/product-management/skills/roadmap-update/SKILL.md) | `anthropics/knowledge-work-plugins` | 根据优先级和依赖关系的变化更新产品路线图。 | [3.4K](https://skills.sh/anthropics/knowledge-work-plugins/roadmap-update) |
| [synthesize-research](https://github.com/anthropics/knowledge-work-plugins/blob/main/product-management/skills/synthesize-research/SKILL.md) | `anthropics/knowledge-work-plugins` | 汇总访谈、问卷和反馈，按频次与影响归纳发现。 | [3.3K](https://skills.sh/anthropics/knowledge-work-plugins/synthesize-research) |
| [capacity-plan](https://github.com/anthropics/knowledge-work-plugins/blob/main/operations/skills/capacity-plan/SKILL.md) | `anthropics/knowledge-work-plugins` | 对比团队可用工时与项目工作量，找出超负荷的环节和可调整的优先级。 | [3.1K](https://skills.sh/anthropics/knowledge-work-plugins/capacity-plan) |
| [notion-meeting-intelligence](https://github.com/openai/plugins/blob/main/plugins/notion/skills/notion-meeting-intelligence/SKILL.md) | `openai/plugins` | 从 Notion 项目资料准备会议议程、预读材料和待决策事项。 | [15](https://skills.sh/openai/plugins/notion-meeting-intelligence) |

## 人力资源与招聘

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [interview-prep](https://github.com/anthropics/knowledge-work-plugins/blob/main/human-resources/skills/interview-prep/SKILL.md) | `anthropics/knowledge-work-plugins` | 按岗位能力设计结构化面试问题与评分表。 | [4.0K](https://skills.sh/anthropics/knowledge-work-plugins/interview-prep) |
| [performance-review](https://github.com/anthropics/knowledge-work-plugins/blob/main/human-resources/skills/performance-review/SKILL.md) | `anthropics/knowledge-work-plugins` | 整理自评、主管评语和绩效校准所需的行为证据。 | [3.6K](https://skills.sh/anthropics/knowledge-work-plugins/performance-review) |
| [recruiting-pipeline](https://github.com/anthropics/knowledge-work-plugins/blob/main/human-resources/skills/recruiting-pipeline/SKILL.md) | `anthropics/knowledge-work-plugins` | 跟踪招聘各阶段的候选人数、转化和阻塞情况。 | [3.2K](https://skills.sh/anthropics/knowledge-work-plugins/recruiting-pipeline) |
| [org-planning](https://github.com/anthropics/knowledge-work-plugins/blob/main/human-resources/skills/org-planning/SKILL.md) | `anthropics/knowledge-work-plugins` | 按工作目标和现有团队结构梳理编制、汇报关系与岗位需求。 | [3.1K](https://skills.sh/anthropics/knowledge-work-plugins/org-planning) |
| [onboarding](https://github.com/anthropics/knowledge-work-plugins/blob/main/human-resources/skills/onboarding/SKILL.md) | `anthropics/knowledge-work-plugins` | 生成入职准备清单、首周安排和 30、60、90 天目标。 | [3.0K](https://skills.sh/anthropics/knowledge-work-plugins/onboarding) |

## 销售与客户关系

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [competitive-intelligence](https://github.com/anthropics/knowledge-work-plugins/blob/main/sales/skills/competitive-intelligence/SKILL.md) | `anthropics/knowledge-work-plugins` | 汇总竞品差异、销售记录中出现的竞品，以及赢单或失单原因。 | [4.9K](https://skills.sh/anthropics/knowledge-work-plugins/competitive-intelligence) |
| [account-research](https://github.com/anthropics/knowledge-work-plugins/blob/main/sales/skills/account-research/SKILL.md) | `anthropics/knowledge-work-plugins` | 结合公开企业资料与已授权的 CRM 信息，整理潜在客户概况。 | [3.7K](https://skills.sh/anthropics/knowledge-work-plugins/account-research) |
| [call-prep](https://github.com/anthropics/knowledge-work-plugins/blob/main/sales/skills/call-prep/SKILL.md) | `anthropics/knowledge-work-plugins` | 根据历史沟通、参会人和商机阶段准备会议提问与简报。 | [3.3K](https://skills.sh/anthropics/knowledge-work-plugins/call-prep) |
| [pipeline-review](https://github.com/anthropics/knowledge-work-plugins/blob/main/sales/skills/pipeline-review/SKILL.md) | `anthropics/knowledge-work-plugins` | 按阶段检查销售漏斗的转化率、停留时间与风险商机。 | [3.0K](https://skills.sh/anthropics/knowledge-work-plugins/pipeline-review) |

## 财务与经营分析

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [financial-statements](https://github.com/anthropics/knowledge-work-plugins/blob/main/finance/skills/financial-statements/SKILL.md) | `anthropics/knowledge-work-plugins` | 汇总利润表、资产负债表和现金流量表，对比不同期间的变化。 | [5.0K](https://skills.sh/anthropics/knowledge-work-plugins/financial-statements) |
| [reconciliation](https://github.com/anthropics/knowledge-work-plugins/blob/main/finance/skills/reconciliation/SKILL.md) | `anthropics/knowledge-work-plugins` | 核对总账、明细账或银行流水，标出待处理的差额。 | [3.9K](https://skills.sh/anthropics/knowledge-work-plugins/reconciliation) |
| [variance-analysis](https://github.com/anthropics/knowledge-work-plugins/blob/main/finance/skills/variance-analysis/SKILL.md) | `anthropics/knowledge-work-plugins` | 拆解预算与实际差异，用瀑布图和文字说明主要变动因素。 | [3.7K](https://skills.sh/anthropics/knowledge-work-plugins/variance-analysis) |
| [close-management](https://github.com/anthropics/knowledge-work-plugins/blob/main/finance/skills/close-management/SKILL.md) | `anthropics/knowledge-work-plugins` | 编排月结事项和依赖关系，跟踪进度及阻塞。 | [3.3K](https://skills.sh/anthropics/knowledge-work-plugins/close-management) |

## 电商运营与商品管理

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [cross-border-ecommerce](https://github.com/nexscope-ai/eCommerce-Skills/blob/main/cross-border-ecommerce/SKILL.md) | `nexscope-ai/eCommerce-Skills` | 对比目标市场、履约方式和本地支付需求，列出分阶段拓展方案。 | [63.3K](https://skills.sh/nexscope-ai/ecommerce-skills/cross-border-ecommerce) |
| [product-description-generator](https://github.com/nexscope-ai/eCommerce-Skills/blob/main/product-description-generator/SKILL.md) | `nexscope-ai/eCommerce-Skills` | 根据商品规格为不同平台起草标题、卖点、详情和搜索关键词。 | [1.9K](https://skills.sh/nexscope-ai/ecommerce-skills/product-description-generator) |
| [ecommerce-growth-strategy](https://github.com/nexscope-ai/eCommerce-Skills/blob/main/ecommerce-growth-strategy/SKILL.md) | `nexscope-ai/eCommerce-Skills` | 结合获客成本、客单价和复购情况，确定增长优先级和阶段计划。 | [1.8K](https://skills.sh/nexscope-ai/ecommerce-skills/ecommerce-growth-strategy) |
| [etsy-seo](https://github.com/nexscope-ai/eCommerce-Skills/blob/main/etsy-seo/SKILL.md) | `nexscope-ai/eCommerce-Skills` | 检查 Etsy 商品标题、标签和描述，给出搜索词和优化建议。 | [1.7K](https://skills.sh/nexscope-ai/ecommerce-skills/etsy-seo) |
| [product-review-analysis](https://github.com/nexscope-ai/eCommerce-Skills/blob/main/product-review-analysis/SKILL.md) | `nexscope-ai/eCommerce-Skills` | 从商品评价汇总常见问题、好评主题和改进需求。 | [1.6K](https://skills.sh/nexscope-ai/ecommerce-skills/product-review-analysis) |
| [ecommerce-returns-management](https://github.com/nexscope-ai/eCommerce-Skills/blob/main/ecommerce-returns-management/SKILL.md) | `nexscope-ai/eCommerce-Skills` | 分析退货原因和逆向物流流程，找出可改进的环节。 | [1.4K](https://skills.sh/nexscope-ai/ecommerce-skills/ecommerce-returns-management) |
| [shopify-inventory-management](https://github.com/nexscope-ai/eCommerce-Skills/blob/main/shopify-inventory-management/SKILL.md) | `nexscope-ai/eCommerce-Skills` | 规划 Shopify 多仓库存、调拨、补货预警和安全库存。 | [1.3K](https://skills.sh/nexscope-ai/ecommerce-skills/shopify-inventory-management) |

## 课堂教学与学习评估

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [k12-lesson-differentiation](https://github.com/anthropics/k12-teacher-skills/blob/main/plugin/skills/k12-lesson-differentiation/SKILL.md) | `anthropics/k12-teacher-skills` | 把现有教案改编为分层材料，让不同水平的学生学习相同的核心内容。 | [246](https://skills.sh/anthropics/k12-teacher-skills/k12-lesson-differentiation) |
| [k12-lesson-plan-creation](https://github.com/anthropics/k12-teacher-skills/blob/main/plugin/skills/k12-lesson-plan-creation/SKILL.md) | `anthropics/k12-teacher-skills` | 按年级、学科和适用课程标准编写教案、学生材料和课堂观察模板。 | [225](https://skills.sh/anthropics/k12-teacher-skills/k12-lesson-plan-creation) |
| [k12-check-for-understanding](https://github.com/anthropics/k12-teacher-skills/blob/main/plugin/skills/k12-check-for-understanding/SKILL.md) | `anthropics/k12-teacher-skills` | 围绕数学常见误区设计短测，结合学生作答整理后续教学建议。 | [144](https://skills.sh/anthropics/k12-teacher-skills/k12-check-for-understanding) |
| [k12-lesson-prep](https://github.com/anthropics/k12-teacher-skills/blob/main/plugin/skills/k12-lesson-prep/SKILL.md) | `anthropics/k12-teacher-skills` | 逐步推演现有教案的关键课堂任务，整理供教师使用的备课笔记。 | [141](https://skills.sh/anthropics/k12-teacher-skills/k12-lesson-prep) |

## 科研方法与实验设计

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [scientific-critical-thinking](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-critical-thinking/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 评估研究结论的证据质量，检查研究设计、混杂因素和可复现性。 | [2.8K](https://skills.sh/k-dense-ai/scientific-agent-skills/scientific-critical-thinking) |
| [peer-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/peer-review/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 按研究方法、统计、结果解释和报告完整性审阅论文或研究稿。 | [2.6K](https://skills.sh/k-dense-ai/scientific-agent-skills/peer-review) |
| [statsmodels](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statsmodels/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 用 Python 做回归、假设检验和时间序列分析，并检查统计模型的诊断结果。 | [2.5K](https://skills.sh/k-dense-ai/scientific-agent-skills/statsmodels) |
| [hypothesis-generation](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/hypothesis-generation/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 从已有观察提出可证伪的假设，写出预测结果和验证思路。 | [2.5K](https://skills.sh/k-dense-ai/scientific-agent-skills/hypothesis-generation) |
| [experimental-design](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/experimental-design/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 在收集数据前选择实验设计，安排随机化、区组和独立重复，明确对照条件。 | [1.8K](https://skills.sh/k-dense-ai/scientific-agent-skills/experimental-design) |
| [statistical-power](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/statistical-power/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 按效应量、设计和检验目标估算统计功效与所需样本量。 | [1.7K](https://skills.sh/k-dense-ai/scientific-agent-skills/statistical-power) |

## 地理信息与地图制图

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [geomaster](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/geomaster/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 选择矢量、栅格、遥感或地形分析流程，并核对坐标系与输入来源。 | [2.3K](https://skills.sh/k-dense-ai/scientific-agent-skills/geomaster) |
| [geopandas](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/geopandas/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 读取地理矢量文件，用空间连接、裁剪和坐标变换处理地理数据。 | [2.3K](https://skills.sh/k-dense-ai/scientific-agent-skills/geopandas) |
| [maplibre-tile-sources](https://github.com/maplibre/maplibre-agent-skills/blob/main/skills/maplibre-tile-sources/SKILL.md) | `maplibre/maplibre-agent-skills` | 根据数据规模、更新频率和底图选择 GeoJSON、矢量瓦片或栅格瓦片。 | [1.3K](https://skills.sh/maplibre/maplibre-agent-skills/maplibre-tile-sources) |
| [maplibre-pmtiles-patterns](https://github.com/maplibre/maplibre-agent-skills/blob/main/skills/maplibre-pmtiles-patterns/SKILL.md) | `maplibre/maplibre-agent-skills` | 把地图瓦片打包为 PMTiles，并配置从静态存储按需加载。 | [920](https://skills.sh/maplibre/maplibre-agent-skills/maplibre-pmtiles-patterns) |
| [maplibre-cartography](https://github.com/maplibre/maplibre-agent-skills/blob/main/skills/maplibre-cartography/SKILL.md) | `maplibre/maplibre-agent-skills` | 设计 MapLibre 地图的标注、道路、标记和底图样式，改善阅读层次。 | [696](https://skills.sh/maplibre/maplibre-agent-skills/maplibre-cartography) |
| [build-with-arcgis-maplibre](https://github.com/Esri/esri-developer-agent-skills/blob/main/skills/build-with-arcgis-maplibre/SKILL.md) | `Esri/esri-developer-agent-skills` | 在 MapLibre Web 地图中加载 ArcGIS 底图、矢量瓦片和要素图层。 | [19](https://skills.sh/esri/esri-developer-agent-skills/build-with-arcgis-maplibre) |

## 参数化建模与数字制造

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [openscad](https://github.com/mitsuhiko/agent-stuff/blob/main/skills/openscad/SKILL.md) | `mitsuhiko/agent-stuff` | 用 OpenSCAD 编写可调尺寸的模型，检查多角度预览并导出 STL。 | [1.3K](https://skills.sh/mitsuhiko/agent-stuff/openscad) |
| [parametric-3d-printing](https://github.com/flowful-ai/cad-skill/blob/main/SKILL.md) | `flowful-ai/cad-skill` | 用 CadQuery 为外壳、支架等普通零件建模，检查预览和打印尺寸，再导出 STL。 | [375](https://skills.sh/flowful-ai/cad-skill/parametric-3d-printing) |
| [print3d](https://github.com/earthtojake/text-to-cad/blob/main/skills/print3d/SKILL.md) | `earthtojake/text-to-cad` | 用 OrcaSlicer 将 STL、3MF 或 OBJ 切片为 G-code，按打印机型号准备输出文件。 | [342](https://skills.sh/earthtojake/text-to-cad/print3d) |
| [schematic-analyzer](https://github.com/Seeed-Studio/ai-skills/blob/main/skills/schematic-analyzer/SKILL.md) | `Seeed-Studio/ai-skills` | 阅读 KiCad 或 OrCAD/Allegro 原理图，梳理元件、网络和电路模块。 | — |

## 前沿 Skill 选读

从「跨会话开发与并行实现」到「实时语音与视频理解」的 14 个主题收录了近期更新的 Skill，也保留了可供对照的成熟方法。选编时核对了上游指引，尚未逐项实测。可以用公开资料或虚构样例做以下三个练习。

| 想验证的问题 | 推荐做法 | 观察什么 |
| --- | --- | --- |
| 长会话该由谁决定何时压缩？ | 用 [compaction-control-profiling](#上下文管理与压缩实验) 固定模型和任务，逐档缩减上下文预算。 | 分别记录模型主动压缩和框架自动压缩时的任务完成率、遗漏约束数、重读次数。 |
| 智能体给错答案，是检索出错还是生成出错？ | 用[评测与轨迹回放](#智能体评测与轨迹回放)里的 `evaluate-rag` 检查一组带出处的问答，再用同一批题复测。 | 把「没找到原文」和「找到了却答错」分开计数，检查修复是否影响原本答对的题。 |
| 推理服务该选多少张卡？ | 从[容量规划](#推理容量规划与端侧部署)的两项 AISim 指引入手，先根据请求速率和延迟目标选卡，再固定硬件比较配置。 | 记录模拟结果与候选配置，最后用真实硬件压测核对首个 token 的延迟和吞吐量。 |

### 2026 年 12 月上游动态

日期按 GitHub 提交时间（UTC）记录，点击项目名可以查看对应改动。

| 日期 | 项目 | 值得关注的变化 |
| --- | --- | --- |
| 12-17 | [LangChain](https://github.com/langchain-ai/langchain-skills/commit/0bcf6cae1656b34312d653cbed319982fee79e46) | 托管智能体的入口从 `langchain-managed-deep-agents` 更名为 `langchain-managed-agents`，命令行工具仍叫 `mda`。 |
| 12-16 | [Datadog](https://github.com/datadog-labs/agent-skills/commit/cd03d67a0fe323af6a22624cece82f647c013575) | 新增 `dd-instrument-ai-guard`，可通过 MCP 获取当前应用的 AI Guard 接入步骤。 |
| 12-14 | [Scenario Blender](https://github.com/scenario-labs/skills/commit/89a1536b55e4361309dc54491597f9429de2ca43) | `scenario-blender` 迁至独立插件仓库，原有的[三维建模条目](#三维建模与角色动画)已更新。 |
| 12-13 | [Scenario HappyWan](https://github.com/scenario-labs/skills/commit/d468b279650ec64f48e95367af24ea2acda21c80) | 新增多镜头视频创作指引，可用时间码控制镜头节奏，配合音频和角色参考。 |
| 12-10 | [Hugging Face](https://github.com/huggingface/skills/commit/6da9c9fd73dc7845dc809caafba3afd7c9282afb) | 通过 Skills-over-MCP 分发首批技能，支持发布静态网页和分享可公开的会话轨迹。 |
| 12-08 | [NVIDIA Unreal Engine](https://github.com/NVIDIA/skills/commit/204c18af374bf260bba8308c01a2807691cad73d) | 收录引擎会话控制和 GPU 性能分析指引，可从单帧耗时排查卡顿。 |
| 12-07 | [Argent](https://github.com/software-mansion/argent/commit/fefc85b2e5fd179c8d91109773fbd4af9ab62ff8) | 把界面验证和性能分析相关操作归并到 `argent-ui-testing` 和 `argent-profiler` 两个入口。 |
| 12-04 | [Matt Pocock](https://github.com/mattpocock/skills/commit/e007eb33b5fe650cfbadfac8568a49e453a6204a) | `wayfinder` 遇到需要做原型的决策时，交给 `prototype` 定义验证任务。 |
| 12-02 | [NVIDIA AISim](https://github.com/NVIDIA/skills/commit/68a65e50ac0103d58ed8785682caaf5c1a5debec) | 收录两种 CPU 仿真工作流，分别用于推理硬件选型和既定硬件下的部署配置搜索。 |

## 跨会话开发与并行实现

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [handoff](https://github.com/mattpocock/skills/blob/main/skills/productivity/handoff/SKILL.md) | `mattpocock/skills` | 将当前会话整理成交接文档，写清已做的决定、未完成的任务和下一步要读的文件。 | [1.3M](https://skills.sh/mattpocock/skills/handoff) |
| [prototype](https://github.com/mattpocock/skills/blob/main/skills/engineering/prototype/SKILL.md) | `mattpocock/skills` | 用一次性原型验证一个设计问题，例如撤销操作是否能正确恢复状态。 | [1.2M](https://skills.sh/mattpocock/skills/prototype) |
| [wayfinder](https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md) | `mattpocock/skills` | 把跨多次会话的需求拆成相互关联的决策工单，标出哪些问题要先解决。 | [925.9K](https://skills.sh/mattpocock/skills/wayfinder) |
| [writing-for-agents](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md) | `mattpocock/skills` | 编写 AGENTS.md、CLAUDE.md 和 Skill 文档，让智能体先读必要规则，再按任务查细节。 | [680.6K](https://skills.sh/mattpocock/skills/writing-for-agents) |
| [retro](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md) | `mattpocock/skills` | 复盘一次编码会话，从反复查找、误读和返工中找出值得补充的文档或自动检查。 | [473.3K](https://skills.sh/mattpocock/skills/retro) |
| [implement-spec](https://github.com/mattpocock/skills/blob/main/skills/engineering/implement-spec/SKILL.md) | `mattpocock/skills` | 按依赖关系安排子智能体并行实现规格中的工单，在同一条集成分支汇合并验证。 | [470.4K](https://skills.sh/mattpocock/skills/implement-spec) |

## 持久化智能体与沙箱

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [agents-sdk](https://github.com/cloudflare/skills/blob/main/skills/agents-sdk/SKILL.md) | `cloudflare/skills` | 用 Cloudflare Agents SDK 在 Workers 上构建能保存状态、定时执行和调用工具的智能体。 | [154.0K](https://skills.sh/cloudflare/skills/agents-sdk) |
| [sandbox-next](https://github.com/cloudflare/skills/blob/main/skills/sandbox-next/SKILL.md) | `cloudflare/skills` | 用 Cloudflare Sandbox SDK 1.0 预览版隔离运行代码，管理沙箱中的进程和文件。 | [109.5K](https://skills.sh/cloudflare/skills/sandbox-next) |
| [workflow](https://github.com/vercel/workflow/blob/main/skills/workflow/SKILL.md) | `vercel/workflow` | 用 Vercel Workflow SDK 拆分可恢复的步骤，让任务在重启、重试或等待外部事件后继续。 | [5.7K](https://skills.sh/vercel/workflow/workflow) |
| [langchain-managed-agents](https://github.com/langchain-ai/langchain-skills/blob/main/skills/langchain-managed-agents/SKILL.md) | `langchain-ai/langchain-skills` | 用 Python 或 TypeScript 编写 LangSmith 托管智能体，通过 mda 命令行工具测试和部署。 | — |

## 上下文管理与压缩实验

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [context-compression](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/skills/context-compression/SKILL.md) | `muratcankoylan/Agent-Skills-for-Context-Engineering` | 为长会话设计结构化摘要，保留关键决策、修改过的文件和待办事项。 | [1.1K](https://skills.sh/muratcankoylan/agent-skills-for-context-engineering/context-compression) |
| [harness-engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/skills/harness-engineering/SKILL.md) | `muratcankoylan/Agent-Skills-for-Context-Engineering` | 为自动实验划定可修改的代码和固定的评测规则，安排日志记录、回滚和人工确认。 | [269](https://skills.sh/muratcankoylan/agent-skills-for-context-engineering/harness-engineering) |
| [self-managed-context](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/skills/self-managed-context/SKILL.md) | `muratcankoylan/Agent-Skills-for-Context-Engineering` | 让模型自行整理上下文，固定关键指令，记录每次编辑，并在超出预算时回滚。 | [95](https://skills.sh/muratcankoylan/agent-skills-for-context-engineering) |
| [compaction-control-profiling](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/skills/compaction-control-profiling/SKILL.md) | `muratcankoylan/Agent-Skills-for-Context-Engineering` | 实验性指引。逐档收紧上下文预算，对比模型主动压缩与框架自动压缩的效果和资料重读率。 | [10](https://skills.sh/muratcankoylan/agent-skills-for-context-engineering) |

## 智能体评测与轨迹回放

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [validate-evaluator](https://github.com/ai-evals-course/evals-skills/blob/main/skills/validate-evaluator/SKILL.md) | `ai-evals-course/evals-skills` | 用人工标注校准大模型裁判，分开检查它会漏掉哪些错误、又会误判哪些正确回答。 | [1.5K](https://skills.sh/ai-evals-course/evals-skills/validate-evaluator) |
| [evaluate-rag](https://github.com/ai-evals-course/evals-skills/blob/main/skills/evaluate-rag/SKILL.md) | `ai-evals-course/evals-skills` | 分别检查检索结果有没有覆盖证据、生成的回答有没有忠实引用证据。 | [1.3K](https://skills.sh/ai-evals-course/evals-skills/evaluate-rag) |
| [langchain-agent-tracing](https://github.com/langchain-ai/langchain-skills/blob/main/skills/langchain-agent-tracing/SKILL.md) | `langchain-ai/langchain-skills` | 在 LangSmith 中串起多轮对话和工具调用，跟踪请求在哪个步骤偏离预期。 | [1.2K](https://skills.sh/langchain-ai/langchain-skills/langchain-agent-tracing) |
| [langchain-agent-monitoring](https://github.com/langchain-ai/langchain-skills/blob/main/skills/langchain-agent-monitoring/SKILL.md) | `langchain-ai/langchain-skills` | 给线上运行或整段对话打分，按质量信号触发告警或人工复核。 | [1.1K](https://skills.sh/langchain-ai/langchain-skills/langchain-agent-monitoring) |
| [langchain-agent-experiments](https://github.com/langchain-ai/langchain-skills/blob/main/skills/langchain-agent-experiments/SKILL.md) | `langchain-ai/langchain-skills` | 在固定数据集上离线对比两个版本，找出从答对变成答错的样本。 | [910](https://skills.sh/langchain-ai/langchain-skills/langchain-agent-experiments) |
| [agent-observability-replay-trace](https://github.com/datadog-labs/agent-skills/blob/main/agent-observability/agent-observability-replay-trace/SKILL.md) | `datadog-labs/agent-skills` | 取一条 Datadog 运行轨迹，用本地代码重放，对比修改前后的输出。 | [212](https://skills.sh/datadog-labs/agent-skills/agent-observability-replay-trace) |
| [agent-observability-build-eval-from-annotations](https://github.com/datadog-labs/agent-skills/blob/main/agent-observability/agent-observability-build-eval-from-annotations/SKILL.md) | `datadog-labs/agent-skills` | 从 Datadog 人工标注中提炼评分标准，迭代评测提示词，保留表现更好的版本。 | [95](https://skills.sh/datadog-labs/agent-skills/agent-observability-build-eval-from-annotations) |
| [dd-instrument-ai-guard](https://github.com/datadog-labs/agent-skills/blob/main/dd-instrument-ai-guard/SKILL.md) | `datadog-labs/agent-skills` | 借助 Datadog MCP 为 Python、Node.js 或 Ruby 大模型应用接入 AI Guard，检查接入是否生效。 | — |

## 联网研究与知识整理

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [research](https://github.com/mattpocock/skills/blob/main/skills/engineering/research/SKILL.md) | `mattpocock/skills` | 围绕一个问题查阅一手资料，将证据、结论和出处整理成仓库里的 Markdown 文件。 | [924.1K](https://skills.sh/mattpocock/skills/research) |
| [firecrawl-monitor](https://github.com/firecrawl/skills/blob/main/skills/core/firecrawl-monitor/SKILL.md) | `firecrawl/skills` | 定期检查指定网页的变化，通过邮件或 Webhook 通知更新，适合跟踪版本说明。 | [9.2K](https://skills.sh/firecrawl/skills/firecrawl-monitor) |
| [firecrawl-deep-research](https://github.com/firecrawl/skills/blob/main/skills/workflows/firecrawl-deep-research/SKILL.md) | `firecrawl/skills` | 围绕同一问题交叉核对多个来源，把反方观点、未解问题和引文写进报告。 | [6.1K](https://skills.sh/firecrawl/skills/firecrawl-deep-research) |
| [firecrawl-research-papers](https://github.com/firecrawl/skills/blob/main/skills/workflows/firecrawl-research-papers/SKILL.md) | `firecrawl/skills` | 用语义检索查找论文，沿相关文献扩展阅读，再回到正文核实关键论断。 | [5.9K](https://skills.sh/firecrawl/skills/firecrawl-research-papers) |
| [firecrawl-knowledge-ingest](https://github.com/firecrawl/skills/blob/main/skills/workflows/firecrawl-knowledge-ingest/SKILL.md) | `firecrawl/skills` | 将允许采集的文档站点导出为本地 Markdown 或 JSON，处理分页和动态加载的内容。 | [3.4K](https://skills.sh/firecrawl/skills/firecrawl-knowledge-ingest) |

## 通过 MCP 分享成果

这两项通过 [Hugging Face 的 MCP 服务](https://github.com/huggingface/skills/blob/main/mcp-skills/README.md)分发，使用前需连接服务并完成认证。下表链接到 PTC 版本的指引。练习时只用自行编写的虚构内容，发布前先核对可见范围和上传内容。

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [hf-share-trace](https://github.com/huggingface/skills/blob/main/mcp-skills/ptc/hf-share-trace/SKILL.md) | `huggingface/skills` | 经授权将可公开的 Codex、Claude Code 等会话轨迹分享至 Hugging Face Hub，方便复查工具调用顺序。 | [1](https://skills.sh/huggingface/skills) |
| [hf-space-static](https://github.com/huggingface/skills/blob/main/mcp-skills/ptc/hf-space-static/SKILL.md) | `huggingface/skills` | 将静态 HTML、CSS 和 JavaScript 页面发布或更新到 Hugging Face Spaces，适合交互报告与演示。 | [1](https://skills.sh/huggingface/skills) |

## 桌面交互与移动端验证

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [argent-lens](https://github.com/software-mansion/argent/blob/main/packages/skills/skills/argent-lens/SKILL.md) | `software-mansion/argent` | 启用 Argent Lens 后，在当前界面展示多套设计方案，直接比较排版和交互差异。 | [31.7K](https://skills.sh/software-mansion/argent/argent-lens) |
| [agent-desktop](https://github.com/vercel-labs/agent-desktop/blob/main/skills/agent-desktop/SKILL.md) | `vercel-labs/agent-desktop` | 通过原生辅助功能树定位控件，在 macOS、Windows 或 Linux 应用中执行操作并读取结果。 | [17.7K](https://skills.sh/vercel-labs/agent-desktop/agent-desktop) |
| [argent-ui-testing](https://github.com/software-mansion/argent/blob/main/packages/skills/skills/argent-ui-testing/SKILL.md) | `software-mansion/argent` | 逐步复测界面操作，对比基准截图，录制复现过程并检查运行时权限。 | [1.2K](https://skills.sh/software-mansion/argent/argent-ui-testing) |
| [argent-profiler](https://github.com/software-mansion/argent/blob/main/packages/skills/skills/argent-profiler/SKILL.md) | `software-mansion/argent` | 用 Hermes、Instruments 或 Perfetto 分析 React Native 和原生应用的卡顿、重复渲染与内存消耗。 | [1.2K](https://skills.sh/software-mansion/argent/argent-profiler) |

## 自动实验与模型可解释性

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [data-designer](https://github.com/NVIDIA/skills/blob/main/skills/data-designer/SKILL.md) | `NVIDIA/skills` | 把数据需求写成合成数据生成流程，定义各列的生成方式和依赖关系。 | [2.8K](https://skills.sh/nvidia/skills/data-designer) |
| [nemo-rl-auto-research](https://github.com/NVIDIA/skills/blob/main/skills/nemo-rl-auto-research/SKILL.md) | `NVIDIA/skills` | 先为 NeMo RL 训练建立基线，再逐轮检验假设，记录实验配置和结果。 | [1.9K](https://skills.sh/nvidia/skills/nemo-rl-auto-research) |
| [autoresearch](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/0-autoresearch-skill/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 把快速实验和阶段性复盘分成两层，让前几轮的观察决定下一步检验哪个假设。 | [1.4K](https://skills.sh/orchestra-research/ai-research-skills/autoresearch) |
| [transformer-lens-interpretability](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/04-mechanistic-interpretability/transformer-lens/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 用 TransformerLens 缓存和替换中间激活，观察哪些层或注意力头改变了预测。 | [1.2K](https://skills.sh/orchestra-research/ai-research-skills/transformer-lens-interpretability) |
| [sparse-autoencoder-training](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/04-mechanistic-interpretability/saelens/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 用 SAELens 训练稀疏自编码器，从混合的神经网络激活中分离可分析的特征。 | [888](https://skills.sh/orchestra-research/ai-research-skills/sparse-autoencoder-training) |

## 强化学习与推理加速

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [tilegym-cutile-autotuning](https://github.com/NVIDIA/skills/blob/main/skills/tilegym-cutile-autotuning/SKILL.md) | `NVIDIA/skills` | 为 NVIDIA cuTile 算子设置候选参数，搜索并验证适合目标输入形状的配置。 | [1.5K](https://skills.sh/nvidia/skills/tilegym-cutile-autotuning) |
| [grpo-rl-training](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/06-post-training/grpo-rl-training/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 用 TRL 为同一道题采样多份回答，设计奖励并按组内相对得分进行 GRPO 微调。 | [1.3K](https://skills.sh/orchestra-research/ai-research-skills/grpo-rl-training) |
| [verl-rl-training](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/06-post-training/verl/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 用 verl 组织分布式强化学习训练，衔接回答生成、奖励计算与策略更新。 | [1.3K](https://skills.sh/orchestra-research/ai-research-skills/verl-rl-training) |
| [sglang](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/12-inference-serving/sglang/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 用 SGLang 复用多轮请求的提示前缀，约束 JSON 输出格式并处理工具调用。 | [1.2K](https://skills.sh/orchestra-research/ai-research-skills/sglang) |
| [speculative-decoding](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/19-emerging-techniques/speculative-decoding/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 对比草稿模型、Medusa 多头预测和前瞻解码，检查候选接受率与生成延迟。 | [1.2K](https://skills.sh/orchestra-research/ai-research-skills/speculative-decoding) |
| [cuda-kernels](https://github.com/huggingface/kernels/blob/main/kernel-builder/skills/cuda-kernels/SKILL.md) | `huggingface/kernels` | 为 Hugging Face Diffusers 或 Transformers 编写 CUDA 算子，比较不同实现的性能。 | [224](https://skills.sh/huggingface/kernels/cuda-kernels) |

## 推理容量规划与端侧部署

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [dynamo-router-starter](https://github.com/NVIDIA/skills/blob/main/skills/dynamo-router-starter/SKILL.md) | `NVIDIA/skills` | 配置 NVIDIA Dynamo 路由，比较轮询、复用 KV 缓存和优先选择低负载实例等策略。 | [1.9K](https://skills.sh/nvidia/skills/dynamo-router-starter) |
| [jetson-inference-mem-tune](https://github.com/NVIDIA/skills/blob/main/skills/jetson-inference-mem-tune/SKILL.md) | `NVIDIA/skills` | 为 Jetson 上的语言或视觉语言模型选择推理框架，按可用内存调整运行参数。 | [1.2K](https://skills.sh/nvidia/skills/jetson-inference-mem-tune) |
| [aisim-gpu-selection-and-sizing](https://github.com/NVIDIA/skills/blob/main/skills/aisim-gpu-selection-and-sizing/SKILL.md) | `NVIDIA/skills` | 给定请求速率和延迟目标，用 AISim 在 CPU 上估算推理需要的 GPU 型号和数量。 | [16](https://skills.sh/nvidia/skills/aisim-gpu-selection-and-sizing) |
| [aisim-deployment-search](https://github.com/NVIDIA/skills/blob/main/skills/aisim-deployment-search/SKILL.md) | `NVIDIA/skills` | 已确定 GPU 型号和数量时，用 AISim 模拟同一模型的多套服务配置并排序。 | — |

## 机器人策略与物理仿真

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [omniverse-cad-to-simready](https://github.com/NVIDIA/skills/blob/main/skills/omniverse-cad-to-simready/SKILL.md) | `NVIDIA/skills` | 将 CAD 模型整理为可仿真的 USD 资产，补齐材质、碰撞体和物理属性。 | [2.5K](https://skills.sh/nvidia/skills/omniverse-cad-to-simready) |
| [physical-ai-neural-reconstruction](https://github.com/NVIDIA/skills/blob/main/skills/physical-ai-neural-reconstruction/SKILL.md) | `NVIDIA/skills` | 用 NVIDIA NuRec 处理三维高斯重建、USDZ 渲染与传感器仿真。 | [2.2K](https://skills.sh/nvidia/skills/physical-ai-neural-reconstruction) |
| [physical-ai-video-data-augmentation](https://github.com/NVIDIA/skills/blob/main/skills/physical-ai-video-data-augmentation/SKILL.md) | `NVIDIA/skills` | 用 NVIDIA OSMO 编排视频数据增强和自动标注任务，在提交前校验输入配置。 | [2.0K](https://skills.sh/nvidia/skills/physical-ai-video-data-augmentation) |
| [fine-tuning-openvla-oft](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/18-multimodal/openvla-oft/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 用 LoRA 微调带连续动作预测头的 OpenVLA 策略，在 LIBERO 仿真任务中验证表现。 | [1.1K](https://skills.sh/orchestra-research/ai-research-skills/fine-tuning-openvla-oft) |
| [fine-tuning-serving-openpi](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/18-multimodal/openpi/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 微调并部署 OpenPI 的 π0 系列策略，核对观测数据的归一化和推理服务输出的动作。 | [1.1K](https://skills.sh/orchestra-research/ai-research-skills/fine-tuning-serving-openpi) |
| [evaluating-cosmos-policy](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/18-multimodal/cosmos-policy/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 在 LIBERO 或 RoboCasa 中评估 NVIDIA Cosmos Policy，比较操作任务成功率与推理延迟。 | [1.1K](https://skills.sh/orchestra-research/ai-research-skills/evaluating-cosmos-policy) |

## 可编程设计与空间交互

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [scenario-walkable-room](https://github.com/scenario-labs/skills/blob/main/skills/scenario-walkable-room/SKILL.md) | `scenario-labs/skills` | 用一张室内照片生成可在浏览器漫游的房间，把小物件还原成可交互的模型。 | [1.2K](https://skills.sh/scenario-labs/skills/scenario-walkable-room) |
| [figma-shaders](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-shaders/SKILL.md) | `figma/mcp-server-guide` | 在 Figma 中编写着色器，生成程序化纹理、扭曲或发光效果。 | [1.1K](https://skills.sh/figma/mcp-server-guide/figma-shaders) |
| [figma-generative-plugins](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-generative-plugins/SKILL.md) | `figma/mcp-server-guide` | 把需要反复执行的设计操作做成 Figma 生成式插件，调整参数后重新生成图层。 | [1.1K](https://skills.sh/figma/mcp-server-guide/figma-generative-plugins) |
| [figma-3d-transforms](https://github.com/figma/mcp-server-guide/blob/main/skills/figma-3d-transforms/SKILL.md) | `figma/mcp-server-guide` | 为图层设置纵深、倾斜和透视，制作等距视图或视差效果。 | [468](https://skills.sh/figma/mcp-server-guide/figma-3d-transforms) |
| [ue-profile-gpu](https://github.com/NVIDIA/skills/blob/main/skills/ue-profile-gpu/SKILL.md) | `NVIDIA/skills` | 分析 Unreal Engine 的单帧 GPU 耗时和性能记录，定位引起掉帧的渲染步骤。 | [12](https://skills.sh/nvidia/skills/ue-profile-gpu) |
| [ue-run](https://github.com/NVIDIA/skills/blob/main/skills/ue-run/SKILL.md) | `NVIDIA/skills` | 在 Windows 上检查 Unreal Engine 项目、地图和插件，启动并控制引擎会话。 | [3](https://skills.sh/nvidia/skills/ue-run) |

## 多模态创作与质量评估

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [scenario-refine-loop](https://github.com/scenario-labs/skills/blob/main/skills/scenario-refine-loop/SKILL.md) | `scenario-labs/skills` | 按创作要求逐项检查生成结果，决定下一轮是改提示词、局部修补还是切换模型。 | [1.7K](https://skills.sh/scenario-labs/skills/scenario-refine-loop) |
| [scenario-model-comparison](https://github.com/scenario-labs/skills/blob/main/skills/scenario-model-comparison/SKILL.md) | `scenario-labs/skills` | 固定提示词和输入素材，对比多个生成模型的画面质量、耗时与费用。 | [1.3K](https://skills.sh/scenario-labs/skills/scenario-model-comparison) |
| [scenario-seedance-drafts](https://github.com/scenario-labs/skills/blob/main/skills/scenario-seedance-drafts/SKILL.md) | `scenario-labs/skills` | 先用 Seedance 生成多版 480p 镜头预览，选定构图与运动方式后再制作高清版本。 | [1.2K](https://skills.sh/scenario-labs/skills/scenario-seedance-drafts) |
| [scenario-happywan-films](https://github.com/scenario-labs/skills/blob/main/skills/scenario-happywan-films/SKILL.md) | `scenario-labs/skills` | 给 HappyWan 准备带时间码的分镜、角色参考与音频，组织连续镜头和节奏。 | [84](https://skills.sh/scenario-labs/skills/scenario-happywan-films) |
| [scenario-after-effects-expert](https://github.com/scenario-labs/skills/blob/main/skills/dcc/after-effects/scenario-after-effects-expert/SKILL.md) | `scenario-labs/skills` | 通过脚本检查 After Effects 工程，按需调用合成、动画和渲染相关工具。 | [62](https://skills.sh/scenario-labs/skills/scenario-after-effects-expert) |
| [scenario-after-effects-tracking](https://github.com/scenario-labs/skills/blob/main/skills/dcc/after-effects/scenario-after-effects-tracking/SKILL.md) | `scenario-labs/skills` | 跟踪镜头中的目标，修正漂移，让替换画面或叠加素材跟随原镜头运动。 | [59](https://skills.sh/scenario-labs/skills/scenario-after-effects-tracking) |
| [scenario-after-effects-typography](https://github.com/scenario-labs/skills/blob/main/skills/dcc/after-effects/scenario-after-effects-typography/SKILL.md) | `scenario-labs/skills` | 用 After Effects 的文字动画器和范围选择器制作与旁白同步的动态字幕。 | [59](https://skills.sh/scenario-labs/skills/scenario-after-effects-typography) |
| [scenario-mangaka](https://github.com/scenario-labs/skills/blob/main/skills/scenario-mangaka/SKILL.md) | `scenario-labs/skills` | 规划漫画的分格、跨页和从右到左的阅读顺序，统一网点和人物风格。 | [27](https://skills.sh/scenario-labs/skills/scenario-mangaka) |

## 实时语音与视频理解

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [realtime](https://github.com/elevenlabs/skills/blob/main/realtime/SKILL.md) | `elevenlabs/skills` | 为 ElevenLabs 对话智能体选择低延迟语音模型，配置实时会话并排查语音切换问题。 | [8.1K](https://skills.sh/elevenlabs/skills/realtime) |
| [vss-summarize-video](https://github.com/NVIDIA/skills/blob/main/skills/vss-summarize-video/SKILL.md) | `NVIDIA/skills` | 用 NVIDIA VSS 分析录播视频，经人工确认后生成内容摘要。 | [2.0K](https://skills.sh/nvidia/skills/vss-summarize-video) |
| [vss-ask-video](https://github.com/NVIDIA/skills/blob/main/skills/vss-ask-video/SKILL.md) | `NVIDIA/skills` | 针对已分析的视频继续追问，结合存储的分析结果回到相关时间段核对。 | [1.9K](https://skills.sh/nvidia/skills/vss-ask-video) |

## Harness 设计与执行循环

先读 [Agent Harness 工程实践](harness/README.md)，或从已有的 [harness-engineering](#上下文管理与压缩实验) 入手，确定哪些文件允许改动、哪些验收规则必须固定。

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [continuous-agent-loop](https://github.com/affaan-m/ECC/blob/main/skills/continuous-agent-loop/SKILL.md) | `affaan-m/ECC` | 把长任务拆成可重复执行的步骤，为每轮安排自检、暂停条件和失败后的恢复动作。 | [7.9K](https://skills.sh/affaan-m/ecc/continuous-agent-loop) |
| [loop-design-check](https://github.com/affaan-m/ECC/blob/main/skills/loop-design-check/SKILL.md) | `affaan-m/ECC` | 审查循环的退出条件，找出无效重试、绕过验收和过早宣告成功的路径。 | [6.6K](https://skills.sh/affaan-m/ecc/loop-design-check) |
| [deepseek-harness-setup](https://github.com/affaan-m/ECC/blob/main/skills/deepseek-harness-setup/SKILL.md) | `affaan-m/ECC` | 按 ECC 社区指南在 DeepSeek Harness 中接入 Skill 和钩子，排查加载顺序及事件兼容性。 | [3.9K](https://skills.sh/affaan-m/ecc/deepseek-harness-setup) |
| [filesystem-context](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/skills/filesystem-context/SKILL.md) | `muratcankoylan/Agent-Skills-for-Context-Engineering` | 把长工具输出、任务进度和交接记录写入文件，下一轮只读需要的片段。 | [560](https://skills.sh/muratcankoylan/agent-skills-for-context-engineering/filesystem-context) |
| [tool-design](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/skills/tool-design/SKILL.md) | `muratcankoylan/Agent-Skills-for-Context-Engineering` | 明确工具的用途、输入参数、返回格式和出错后的恢复步骤，让模型能选对工具并修正调用。 | [419](https://skills.sh/muratcankoylan/agent-skills-for-context-engineering/tool-design) |
| [harness-engineering-playbook](https://github.com/broomva/skills/blob/main/skills/governance/harness-engineering-playbook/SKILL.md) | `broomva/skills` | 用 AGENTS.md 指引仓库导航，以 PLANS.md 记录计划，再把可重复的检查接入 CI。 | [21](https://skills.sh/broomva/skills) |

## Harness 验收与迭代

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [verification-loop](https://github.com/affaan-m/ECC/blob/main/skills/verification-loop/SKILL.md) | `affaan-m/ECC` | 用项目指定的命令检查构建、类型、静态分析和测试，最后核对改动范围。 | [9.3K](https://skills.sh/affaan-m/ecc/verification-loop) |
| [eval-harness](https://github.com/affaan-m/ECC/blob/main/skills/eval-harness/SKILL.md) | `affaan-m/ECC` | 编码前先定义能力测试和回归用例，分别统计多次尝试中至少一次通过和每次都通过的比例。 | [8.3K](https://skills.sh/affaan-m/ecc/eval-harness) |
| [agent-eval](https://github.com/affaan-m/ECC/blob/main/skills/agent-eval/SKILL.md) | `affaan-m/ECC` | 用同一批任务对照不同编码智能体或配置，记录通过率、耗时、费用和多次运行的一致性。 | [7.8K](https://skills.sh/affaan-m/ecc/agent-eval) |
| [gan-style-harness](https://github.com/affaan-m/ECC/blob/main/skills/gan-style-harness/SKILL.md) | `affaan-m/ECC` | 把实现和评审交给两个角色，让评审者依据验收条件给出具体反馈，再由实现者修订。 | [6.7K](https://skills.sh/affaan-m/ecc/gan-style-harness) |
| [self-improvement-loops](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/skills/self-improvement-loops/SKILL.md) | `muratcankoylan/Agent-Skills-for-Context-Engineering` | 从失败轨迹提出小范围的 Harness 修改，用独立评测检查收益和旧任务上的退化。 | [227](https://skills.sh/muratcankoylan/agent-skills-for-context-engineering/self-improvement-loops) |
