# Agent Skills 与 Prompt 实践

这份中文手册可以用来**选 Skill、写 Prompt、复跑案例**。Skill 清单提供上游源码和用途。Prompt 手册汇总官方案例、社区分享与多轮对话练习。

| 从这里开始 | 内容 |
| --- | --- |
| [Agent Skills 清单](#目录) | 来自 30 个 GitHub 仓库的 134 个 Agent Skill，覆盖 19 个主题 |
| [Prompt 实践](prompts/README.md) | 软件工程、数据与大模型、写作与研究的 12 个练习，以及通用模板和改写示例 |
| [官方与社区案例](prompts/resources/README.md) | ChatGPT、Codex、Claude、Gemini、千问、DeepSeek，以及 GitHub 和其他平台的公开案例 |
| [ModelScope 开放权重模型](prompts/resources/modelscope.md) | 更多国内外厂商和研究机构的模型卡、原厂用法与对照练习 |
| [多轮对话练习](prompts/workflows.md) | 用 Codex 和 Claude 做需求实现、缺陷定位、带依据的答复与交接 |
| [Skill 短实测](#短实测) | TDD、CSV 质量检查和 PDF 表格提取的输入、运行结果与复跑命令 |

Skill 是供 Codex、Claude Code、Cursor 等工具按需加载的任务指引。点击技能名可直接查看上游 `SKILL.md`。

**核验日期 2026-12-01。** 各表按 [skills.sh](https://skills.sh/) 页面显示的累计安装量排列，K 表示千，M 表示百万。132 个技能达到 1K 安装量，另收录 LangChain 新版的构建与评测入口。

## 目录

- [Prompt 实践](prompts/README.md) · [官方与社区案例](prompts/resources/README.md) · [多轮对话练习](prompts/workflows.md) · [按任务选 Skill](#按任务选-skill) · [短实测](#短实测) · [选装一个 Skill](#选装一个-skill)
- [产品需求与系统设计](#产品需求与系统设计) · [编码协作与代码审查](#编码协作与代码审查) · [测试与调试](#测试与调试) · [前端与移动开发](#前端与移动开发)
- [界面与视觉设计](#界面与视觉设计) · [系统编程与语言](#系统编程与语言) · [后端开发与数据库](#后端开发与数据库) · [云运维与部署](#云运维与部署)
- [安全与依赖审计](#安全与依赖审计) · [大模型应用与智能体](#大模型应用与智能体) · [机器学习与模型训练](#机器学习与模型训练) · [模型推理与部署](#模型推理与部署)
- [数据工程与科研](#数据工程与科研) · [文档与知识管理](#文档与知识管理) · [办公协作与浏览器自动化](#办公协作与浏览器自动化) · [客户支持与知识库](#客户支持与知识库)
- [内容营销与增长](#内容营销与增长) · [图像与音视频制作](#图像与音视频制作) · [游戏开发](#游戏开发)

## 按任务选 Skill

| 想完成的任务 | 可以搭配的 Skill | 可以从这个小任务开始 |
| --- | --- | --- |
| 把功能想法变成开发计划 | `grill-with-docs` → `writing-plans` → `tdd` | 为团队权限功能明确角色、边界和验收行为，再写第一个测试。 |
| 修复 Web 页面回归 | `systematic-debugging` → `playwright-cli` | 复现登录后跳转失败，保存浏览器轨迹并验证修复。 |
| 给服务补上 CI 与监控 | `github-actions-templates` → `grafana-dashboards` | 配置提交后的构建和测试，做一张展示请求量、错误率和延迟的监控图。 |
| 做一套文档问答 | `rag-implementation` → `langchain-eval-engineering` | 用一小组标注了来源的问答检查检索命中与回答引用。 |
| 部署自己的模型 | `hf-mem` → `llama-cpp` 或 `serving-llms-vllm` | 先估算显存，再按本地试用或并发服务的需求选运行时，测量首词延迟和吞吐。 |
| 把数据整理成汇报 | `exploratory-data-analysis` → `xlsx` → `pptx` | 从订单样例里找出变化明显的指标，整理成数据表和一页复盘。 |
| 处理常见客服问题 | `ticket-triage` → `draft-response` → `kb-article` | 给工单定优先级并拟回复，确认解决步骤后再写成可复用的知识库文章。 |

## 短实测

三个小案例记录了 2026-12-01 的运行环境、样例输入、实际产出和复跑命令。每篇还附一段可复制给 Agent 的任务提示。案例里的 Skill 链接固定到当时读取的版本。

| 案例 | 运行条件 | 实跑结果 |
| --- | --- | --- |
| [TDD 事件计数与去重](examples/tdd-event-counts/README.md) | Python 标准库 `unittest` | 依次观察到未计数、重复计数两种失败，修复后两条测试通过。 |
| [CSV 缺失与集合重叠检查](examples/eda-csv/README.md) | Python 标准库与上游 EDA 脚本 | 扫描 6 行，检出 2 个缺失值和 1 台跨训练集与测试集的设备。 |
| [PDF 跨页订单提取](examples/pdf-table/README.md) | Python、ReportLab 和 pdfplumber。渲染核对使用 Poppler。 | 从两页取回 3 条记录，合计 67.30 美元。 |

## 选装一个 Skill

用 Skills CLI 可以在当前项目按名称安装。例如，下面的命令安装 Matt Pocock 的需求澄清技能。 [Skills CLI 文档](https://github.com/vercel-labs/skills)

```bash
npx skills add mattpocock/skills --skill grill-with-docs
```

浏览器、办公平台和云服务相关技能可能需要对应的 CLI、登录或插件，请按上游仓库的接入说明配置。

## 产品需求与系统设计

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [grill-me](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md) | `mattpocock/skills` | 通过一连串具体问题梳理想法，逐步确认目标、约束和待定决策。 | [1.6M](https://skills.sh/mattpocock/skills/grill-me) |
| [grill-with-docs](https://github.com/mattpocock/skills/blob/main/skills/engineering/grill-with-docs/SKILL.md) | `mattpocock/skills` | 结合现有项目文档澄清需求，把领域术语和设计决定补进文档。 | [1.4M](https://skills.sh/mattpocock/skills/grill-with-docs) |
| [domain-modeling](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md) | `mattpocock/skills` | 从业务流程提炼实体、规则和边界，为设计与实现建立统一术语。 | [1.1M](https://skills.sh/mattpocock/skills/domain-modeling) |
| [to-spec](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md) | `mattpocock/skills` | 把已有讨论整理成可落实的功能规格，并发布到项目的工单系统。 | [871.3K](https://skills.sh/mattpocock/skills/to-spec) |
| [to-tickets](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md) | `mattpocock/skills` | 把规格拆成可独立验证的工单，记录任务之间的依赖和阻塞关系。 | [866.4K](https://skills.sh/mattpocock/skills/to-tickets) |
| [architecture-decision-records](https://github.com/wshobson/agents/blob/main/plugins/documentation-generation/skills/architecture-decision-records/SKILL.md) | `wshobson/agents` | 记录关键技术决策的背景、备选方案和取舍，方便后续复查。 | [26.9K](https://skills.sh/wshobson/agents/architecture-decision-records) |
| [architecture-patterns](https://github.com/wshobson/agents/blob/main/plugins/backend-development/skills/architecture-patterns/SKILL.md) | `wshobson/agents` | 用整洁架构、六边形架构与领域驱动设计组织复杂后端。 | [26.1K](https://skills.sh/wshobson/agents/architecture-patterns) |

## 编码协作与代码审查

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [triage](https://github.com/mattpocock/skills/blob/main/skills/engineering/triage/SKILL.md) | `mattpocock/skills` | 为 issue 和外部 PR 做分诊，验证问题、分类并准备可交给开发者处理的说明。 | [1.1M](https://skills.sh/mattpocock/skills/triage) |
| [code-review](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md) | `mattpocock/skills` | 审查指定 Git 基线之后的改动，检查项目约定、设计取舍和不必要的复杂性。 | [958.2K](https://skills.sh/mattpocock/skills/code-review) |
| [writing-plans](https://github.com/obra/superpowers/blob/main/skills/writing-plans/SKILL.md) | `obra/superpowers` | 把已确定的方案写成有文件路径、实现步骤和验证命令的执行计划。 | [322.2K](https://skills.sh/obra/superpowers/writing-plans) |
| [verification-before-completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md) | `obra/superpowers` | 在宣称完成前运行实际检查，并用最新输出支撑结论。 | [297.1K](https://skills.sh/obra/superpowers/verification-before-completion) |
| [using-git-worktrees](https://github.com/obra/superpowers/blob/main/skills/using-git-worktrees/SKILL.md) | `obra/superpowers` | 为并行分支准备隔离的 Git 工作区，先验证基础状态再开始修改。 | [250.5K](https://skills.sh/obra/superpowers/using-git-worktrees) |

## 测试与调试

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [tdd](https://github.com/mattpocock/skills/blob/main/skills/engineering/tdd/SKILL.md) | `mattpocock/skills` | 用失败测试、最小实现和重构的循环推动功能开发和缺陷修复。 | [1.3M](https://skills.sh/mattpocock/skills/tdd) |
| [diagnosing-bugs](https://github.com/mattpocock/skills/blob/main/skills/engineering/diagnosing-bugs/SKILL.md) | `mattpocock/skills` | 建立可重复的反馈循环，逐个验证假设，定位复杂缺陷和性能回退。 | [994.6K](https://skills.sh/mattpocock/skills/diagnosing-bugs) |
| [systematic-debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) | `obra/superpowers` | 先追踪现象和根因，再用最小改动验证修复，适合回归和集成故障。 | [355.6K](https://skills.sh/obra/superpowers/systematic-debugging) |
| [playwright-cli](https://github.com/microsoft/playwright-cli/blob/main/skills/playwright-cli/SKILL.md) | `microsoft/playwright-cli` | 通过 CLI 控制浏览器、记录轨迹和调试 Playwright 测试。 | [231.8K](https://skills.sh/microsoft/playwright-cli/playwright-cli) |
| [webapp-testing](https://github.com/anthropics/skills/blob/main/skills/webapp-testing/SKILL.md) | `anthropics/skills` | 用 Playwright 跑本地 Web 应用的交互，截图并检查浏览器日志。 | [219.1K](https://skills.sh/anthropics/skills/webapp-testing) |
| [vitest](https://github.com/antfu/skills/blob/main/skills/vitest/SKILL.md) | `antfu/skills` | 在 Vite 项目里配置 Vitest，编写测试并处理 mock、覆盖率和快照。 | [50.1K](https://skills.sh/antfu/skills/vitest) |
| [python-testing-patterns](https://github.com/wshobson/agents/blob/main/plugins/python-development/skills/python-testing-patterns/SKILL.md) | `wshobson/agents` | 用 pytest 的 fixture、参数化和 mock 构建可维护的 Python 测试。 | [42.1K](https://skills.sh/wshobson/agents/python-testing-patterns) |
| [property-based-testing](https://github.com/trailofbits/skills/blob/main/plugins/property-based-testing/skills/property-based-testing/SKILL.md) | `trailofbits/skills` | 为数据转换、编码和状态逻辑定义不变量，让测试生成更多边界输入。 | [9.0K](https://skills.sh/trailofbits/skills/property-based-testing) |

## 前端与移动开发

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [vercel-react-best-practices](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-best-practices/SKILL.md) | `vercel-labs/agent-skills` | 检查 React 和 Next.js 的请求瀑布、包体积与重渲染，找出性能瓶颈。 | [948.0K](https://skills.sh/vercel-labs/agent-skills/vercel-react-best-practices) |
| [vercel-composition-patterns](https://github.com/vercel-labs/agent-skills/blob/main/skills/composition-patterns/SKILL.md) | `vercel-labs/agent-skills` | 用组合组件和共享状态设计更好扩展的 React 组件 API。 | [482.4K](https://skills.sh/vercel-labs/agent-skills/vercel-composition-patterns) |
| [vercel-react-native-skills](https://github.com/vercel-labs/agent-skills/blob/main/skills/react-native-skills/SKILL.md) | `vercel-labs/agent-skills` | 调整 React Native 与 Expo 的列表、布局和动画，改善移动端体验。 | [295.9K](https://skills.sh/vercel-labs/agent-skills/vercel-react-native-skills) |
| [shadcn](https://github.com/shadcn-ui/ui/blob/main/skills/shadcn/SKILL.md) | `shadcn-ui/ui` | 结合项目的组件配置查找、安装和组合 shadcn/ui 组件。 | [166.3K](https://skills.sh/shadcn-ui/ui/shadcn) |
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
| [brand-guidelines](https://github.com/anthropics/skills/blob/main/skills/brand-guidelines/SKILL.md) | `anthropics/skills` | 把 Anthropic 官方配色、字体和视觉风格应用到符合该品牌的材料。 | [125.9K](https://skills.sh/anthropics/skills/brand-guidelines) |
| [tailwind-design-system](https://github.com/wshobson/agents/blob/main/plugins/frontend-mobile-development/skills/tailwind-design-system/SKILL.md) | `wshobson/agents` | 用设计令牌和组件模式建立统一的 Tailwind 界面体系。 | [76.5K](https://skills.sh/wshobson/agents/tailwind-design-system) |
| [mobile-android-design](https://github.com/wshobson/agents/blob/main/plugins/ui-design/skills/mobile-android-design/SKILL.md) | `wshobson/agents` | 按照 Material Design 3 和 Jetpack Compose 的惯例设计 Android 界面。 | [27.5K](https://skills.sh/wshobson/agents/mobile-android-design) |
| [mobile-ios-design](https://github.com/wshobson/agents/blob/main/plugins/ui-design/skills/mobile-ios-design/SKILL.md) | `wshobson/agents` | 依据 Apple 的交互规范与 SwiftUI 模式设计 iOS 页面。 | [25.5K](https://skills.sh/wshobson/agents/mobile-ios-design) |

## 系统编程与语言

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [typescript-advanced-types](https://github.com/wshobson/agents/blob/main/plugins/javascript-typescript/skills/typescript-advanced-types/SKILL.md) | `wshobson/agents` | 用泛型、条件类型和映射类型表达复杂约束，减少重复的手写类型。 | [103.2K](https://skills.sh/wshobson/agents/typescript-advanced-types) |
| [rust-async-patterns](https://github.com/wshobson/agents/blob/main/plugins/systems-programming/skills/rust-async-patterns/SKILL.md) | `wshobson/agents` | 处理 Tokio 下的异步任务、并发原语、超时和错误传播。 | [22.8K](https://skills.sh/wshobson/agents/rust-async-patterns) |
| [modern-python](https://github.com/trailofbits/skills/blob/main/plugins/modern-python/skills/modern-python/SKILL.md) | `trailofbits/skills` | 用 uv、Ruff 等工具搭建或迁移 Python 项目，统一依赖和检查流程。 | [10.5K](https://skills.sh/trailofbits/skills/modern-python) |
| [golang-patterns](https://github.com/affaan-m/ECC/blob/main/skills/golang-patterns/SKILL.md) | `affaan-m/ECC` | 按 Go 惯例编写接口、错误处理和并发代码，适合服务与命令行程序。 | [7.7K](https://skills.sh/affaan-m/ecc/golang-patterns) |
| [cpp-coding-standards](https://github.com/affaan-m/ECC/blob/main/skills/cpp-coding-standards/SKILL.md) | `affaan-m/ECC` | 按照现代 C++ 规范处理资源所有权、对象生命周期和类型安全。 | [7.7K](https://skills.sh/affaan-m/ecc/cpp-coding-standards) |

## 后端开发与数据库

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [supabase-postgres-best-practices](https://github.com/supabase/agent-skills/blob/main/skills/supabase-postgres-best-practices/SKILL.md) | `supabase/agent-skills` | 为 PostgreSQL 审查查询、索引、连接池、锁和行级访问策略。 | [503.9K](https://skills.sh/supabase/agent-skills/supabase-postgres-best-practices) |
| [supabase](https://github.com/supabase/agent-skills/blob/main/skills/supabase/SKILL.md) | `supabase/agent-skills` | 为 Supabase 应用处理数据库、认证、存储和常见服务端集成。 | [379.6K](https://skills.sh/supabase/agent-skills/supabase) |
| [stripe-best-practices](https://github.com/stripe/ai/blob/main/skills/stripe-best-practices/SKILL.md) | `stripe/ai` | 根据业务场景选择 Stripe Checkout、订阅或 Connect 等支付集成方式。 | [105.0K](https://skills.sh/stripe/ai/stripe-best-practices) |
| [nodejs-backend-patterns](https://github.com/wshobson/agents/blob/main/plugins/javascript-typescript/skills/nodejs-backend-patterns/SKILL.md) | `wshobson/agents` | 组织 Node.js 服务的路由、中间件、数据访问和错误处理。 | [51.5K](https://skills.sh/wshobson/agents/nodejs-backend-patterns) |
| [api-design-principles](https://github.com/wshobson/agents/blob/main/plugins/backend-development/skills/api-design-principles/SKILL.md) | `wshobson/agents` | 设计一致的 REST 或 GraphQL 接口，处理资源命名、错误和版本演进。 | [32.4K](https://skills.sh/wshobson/agents/api-design-principles) |
| [fastapi-templates](https://github.com/wshobson/agents/blob/main/plugins/api-scaffolding/skills/fastapi-templates/SKILL.md) | `wshobson/agents` | 用 FastAPI 搭建含依赖注入、数据模型、异步接口和测试的服务。 | [27.2K](https://skills.sh/wshobson/agents/fastapi-templates) |
| [springboot-patterns](https://github.com/affaan-m/ECC/blob/main/skills/springboot-patterns/SKILL.md) | `affaan-m/ECC` | 组织 Spring Boot 的 Web 层、服务层、数据访问和配置。 | [7.5K](https://skills.sh/affaan-m/ecc/springboot-patterns) |

## 云运维与部署

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [azure-diagnostics](https://github.com/microsoft/azure-skills/blob/main/skills/azure-diagnostics/SKILL.md) | `microsoft/azure-skills` | 结合 Azure 监控与日志定位服务故障，生成有证据的排障步骤。 | [788.1K](https://skills.sh/microsoft/azure-skills/azure-diagnostics) |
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
| [supply-chain-risk-auditor](https://github.com/trailofbits/skills/blob/main/plugins/supply-chain-risk-auditor/skills/supply-chain-risk-auditor/SKILL.md) | `trailofbits/skills` | 核对依赖版本、维护状态和已知风险，给升级与替换排序。 | [10.5K](https://skills.sh/trailofbits/skills/supply-chain-risk-auditor) |
| [secure-workflow-guide](https://github.com/trailofbits/skills/blob/main/plugins/building-secure-contracts/skills/secure-workflow-guide/SKILL.md) | `trailofbits/skills` | 为智能合约组织静态检查、升级策略审查与常见安全验证。 | [8.5K](https://skills.sh/trailofbits/skills/secure-workflow-guide) |
| [c-review](https://github.com/trailofbits/skills/blob/main/plugins/c-review/skills/c-review/SKILL.md) | `trailofbits/skills` | 系统检查 C/C++ 代码中的内存错误、整数溢出、竞争条件等安全缺陷。 | [4.9K](https://skills.sh/trailofbits/skills/c-review) |
| [rust-review](https://github.com/trailofbits/skills/blob/main/plugins/rust-review/skills/rust-review/SKILL.md) | `trailofbits/skills` | 审查 Rust 项目的内存安全、unsafe 边界、并发和 FFI。 | [3.4K](https://skills.sh/trailofbits/skills/rust-review) |

## 大模型应用与智能体

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [find-skills](https://github.com/vercel-labs/skills/blob/main/skills/find-skills/SKILL.md) | `vercel-labs/skills` | 根据任务查找可安装的 Agent Skill，定位候选来源和安装入口。 | [4.6M](https://skills.sh/vercel-labs/skills/find-skills) |
| [microsoft-foundry](https://github.com/microsoft/azure-skills/blob/main/skills/microsoft-foundry/SKILL.md) | `microsoft/azure-skills` | 在 Microsoft Foundry 上查找模型并开展部署、调用与评测。 | [797.4K](https://skills.sh/microsoft/azure-skills/microsoft-foundry) |
| [google-agents-cli-adk-code](https://github.com/google/agents-cli/blob/main/skills/google-agents-cli-adk-code/SKILL.md) | `google/agents-cli` | 用 Google ADK 实现 Agent 代码、工具集成和本地运行。 | [606.6K](https://skills.sh/google/agents-cli/google-agents-cli-adk-code) |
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
| [train-sentence-transformers](https://github.com/huggingface/skills/blob/main/skills/train-sentence-transformers/SKILL.md) | `huggingface/skills` | 训练向量检索、相似度或重排序所需的 embedding 和 reranker 模型。 | [1.8K](https://skills.sh/huggingface/skills/train-sentence-transformers) |
| [trl-training](https://github.com/huggingface/skills/blob/main/skills/trl-training/SKILL.md) | `huggingface/skills` | 用 Hugging Face TRL 配置和运行语言模型微调，检查训练产物。 | [1.2K](https://skills.sh/huggingface/skills/trl-training) |
| [hf-mem](https://github.com/huggingface/skills/blob/main/skills/hf-mem/SKILL.md) | `huggingface/skills` | 在下载模型前估算权重、KV 缓存和运行开销所需的显存。 | [1.1K](https://skills.sh/huggingface/skills/hf-mem) |

## 模型推理与部署

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [transformers-js](https://github.com/huggingface/skills/blob/main/skills/transformers-js/SKILL.md) | `huggingface/skills` | 用 JavaScript 或 TypeScript 在浏览器和 Node.js 里运行文本、视觉和音频模型。 | [2.4K](https://skills.sh/huggingface/skills/transformers-js) |
| [serving-llms-vllm](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/12-inference-serving/vllm/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 用 vLLM 提供并发 LLM 推理 API，调整批处理、显存占用与吞吐。 | [1.3K](https://skills.sh/orchestra-research/ai-research-skills/serving-llms-vllm) |
| [huggingface-spaces](https://github.com/huggingface/skills/blob/main/skills/huggingface-spaces/SKILL.md) | `huggingface/skills` | 打包、部署和调试 Hugging Face Spaces 上的 Gradio、Docker 或静态应用。 | [1.3K](https://skills.sh/huggingface/skills/huggingface-spaces) |
| [llama-cpp](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/12-inference-serving/llama-cpp/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 在 CPU、Apple Silicon 或消费级 GPU 上运行 GGUF 模型，适合单机与边缘推理。 | [1.2K](https://skills.sh/orchestra-research/ai-research-skills/llama-cpp) |
| [tensorrt-llm](https://github.com/Orchestra-Research/AI-Research-SKILLs/blob/main/12-inference-serving/tensorrt-llm/SKILL.md) | `Orchestra-Research/AI-Research-SKILLs` | 用 NVIDIA TensorRT-LLM 优化 GPU 推理，处理量化、批处理和多卡部署。 | [1.2K](https://skills.sh/orchestra-research/ai-research-skills/tensorrt-llm) |

## 数据工程与科研

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/literature-review/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 按研究问题搜索、筛选和综合文献，记录检索条件与引用来源。 | [2.8K](https://skills.sh/k-dense-ai/scientific-agent-skills/literature-review) |
| [matplotlib](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/matplotlib/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 用 Matplotlib 绘制统计图、组织多子图并控制导出格式。 | [2.6K](https://skills.sh/k-dense-ai/scientific-agent-skills/matplotlib) |
| [citation-management](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/citation-management/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 核对论文、DOI 和书目信息，整理项目所需的参考文献。 | [2.6K](https://skills.sh/k-dense-ai/scientific-agent-skills/citation-management) |
| [exploratory-data-analysis](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/exploratory-data-analysis/SKILL.md) | `K-Dense-AI/scientific-agent-skills` | 检查支持的本地数据文件中的结构、缺失、分布和异常，整理可复核的分析结果。 | [2.5K](https://skills.sh/k-dense-ai/scientific-agent-skills/exploratory-data-analysis) |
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
| [doc-coauthoring](https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md) | `anthropics/skills` | 逐步获取上下文、打磨文档结构，并检查文档能否独立读懂。 | [108.4K](https://skills.sh/anthropics/skills/doc-coauthoring) |
| [obsidian-markdown](https://github.com/obsidianmd/obsidian-skills/blob/main/plugins/obsidian/skills/obsidian-markdown/SKILL.md) | `obsidianmd/obsidian-skills` | 编辑 Obsidian 笔记中的双链、嵌入、属性和提示框。 | [101.2K](https://skills.sh/obsidianmd/obsidian-skills/obsidian-markdown) |
| [obsidian-bases](https://github.com/obsidianmd/obsidian-skills/blob/main/plugins/obsidian/skills/obsidian-bases/SKILL.md) | `obsidianmd/obsidian-skills` | 为 Obsidian 笔记创建可筛选、排序和计算的数据库视图。 | [86.6K](https://skills.sh/obsidianmd/obsidian-skills/obsidian-bases) |
| [defuddle](https://github.com/obsidianmd/obsidian-skills/blob/main/plugins/obsidian/skills/defuddle/SKILL.md) | `obsidianmd/obsidian-skills` | 从网页提取正文和元数据，生成适合阅读或做笔记的 Markdown。 | [80.5K](https://skills.sh/obsidianmd/obsidian-skills/defuddle) |

## 办公协作与浏览器自动化

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [agent-browser](https://github.com/vercel-labs/agent-browser/blob/main/skills/agent-browser/SKILL.md) | `vercel-labs/agent-browser` | 通过浏览器快照和命令处理网页交互，适合表单与重复工作。 | [1.8M](https://skills.sh/vercel-labs/agent-browser/agent-browser) |
| [lark-doc](https://github.com/larksuite/cli/blob/main/skills/lark-doc/SKILL.md) | `larksuite/cli` | 读取、创建和更新飞书云文档，处理文档里的图片与附件。 | [507.8K](https://skills.sh/larksuite/cli/lark-doc) |
| [lark-base](https://github.com/larksuite/cli/blob/main/skills/lark-base/SKILL.md) | `larksuite/cli` | 搭建和操作飞书多维表格的字段、记录、视图与统计。 | [504.8K](https://skills.sh/larksuite/cli/lark-base) |
| [lark-calendar](https://github.com/larksuite/cli/blob/main/skills/lark-calendar/SKILL.md) | `larksuite/cli` | 查询飞书日程与忙闲信息，安排会议或预订会议室。 | [497.4K](https://skills.sh/larksuite/cli/lark-calendar) |
| [lark-workflow-meeting-summary](https://github.com/larksuite/cli/blob/main/skills/lark-workflow-meeting-summary/SKILL.md) | `larksuite/cli` | 汇总一段时间内的飞书会议纪要，提炼决定和待办。 | [494.0K](https://skills.sh/larksuite/cli/lark-workflow-meeting-summary) |
| [gws-gmail](https://github.com/googleworkspace/cli/blob/main/skills/gws-gmail/SKILL.md) | `googleworkspace/cli` | 用 Google Workspace CLI 搜索、查阅、发送或整理 Gmail 邮件。 | [87.7K](https://skills.sh/googleworkspace/cli/gws-gmail) |
| [gws-drive](https://github.com/googleworkspace/cli/blob/main/skills/gws-drive/SKILL.md) | `googleworkspace/cli` | 通过 CLI 搜索并管理 Google Drive 文件、文件夹和共享云端硬盘。 | [79.6K](https://skills.sh/googleworkspace/cli/gws-drive) |
| [gws-calendar](https://github.com/googleworkspace/cli/blob/main/skills/gws-calendar/SKILL.md) | `googleworkspace/cli` | 查阅 Google 日历日程和忙闲信息，管理会议活动。 | [65.8K](https://skills.sh/googleworkspace/cli/gws-calendar) |
| [gws-sheets](https://github.com/googleworkspace/cli/blob/main/skills/gws-sheets/SKILL.md) | `googleworkspace/cli` | 读取和写入 Google Sheets 的表格范围，适合脚本化表格工作。 | [63.6K](https://skills.sh/googleworkspace/cli/gws-sheets) |

## 客户支持与知识库

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [ticket-triage](https://github.com/anthropics/knowledge-work-plugins/blob/main/customer-support/skills/ticket-triage/SKILL.md) | `anthropics/knowledge-work-plugins` | 按影响和紧急程度为客服工单分类、定优先级并建议转给哪个团队。 | [3.2K](https://skills.sh/anthropics/knowledge-work-plugins/ticket-triage) |
| [kb-article](https://github.com/anthropics/knowledge-work-plugins/blob/main/customer-support/skills/kb-article/SKILL.md) | `anthropics/knowledge-work-plugins` | 把已经解决的问题整理成知识库文章，写清症状、解决步骤和如何确认恢复。 | [3.1K](https://skills.sh/anthropics/knowledge-work-plugins/kb-article) |
| [draft-response](https://github.com/anthropics/knowledge-work-plugins/blob/main/customer-support/skills/draft-response/SKILL.md) | `anthropics/knowledge-work-plugins` | 根据客户问题、服务状态和受众拟一份可审核的回复。 | [3.0K](https://skills.sh/anthropics/knowledge-work-plugins/draft-response) |

## 内容营销与增长

| Skill | 来源 | 简介 | 安装量 |
| --- | --- | --- | ---: |
| [copywriting](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copywriting/SKILL.md) | `coreyhaines31/marketingskills` | 为首页、落地页和产品介绍撰写清晰的价值主张与行动按钮文案。 | [273.6K](https://skills.sh/coreyhaines31/marketingskills/copywriting) |
| [seo-audit](https://github.com/coreyhaines31/marketingskills/blob/main/skills/seo-audit/SKILL.md) | `coreyhaines31/marketingskills` | 检查网站可抓取性、索引、页面结构和搜索表现，列出改进项。 | [272.0K](https://skills.sh/coreyhaines31/marketingskills/seo-audit) |
| [content-strategy](https://github.com/coreyhaines31/marketingskills/blob/main/skills/content-strategy/SKILL.md) | `coreyhaines31/marketingskills` | 结合受众问题和搜索意图制定内容主题、优先级与发布计划。 | [191.5K](https://skills.sh/coreyhaines31/marketingskills/content-strategy) |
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
| [remotion-best-practices](https://github.com/remotion-dev/skills/blob/main/skills/remotion-best-practices/SKILL.md) | `remotion-dev/skills` | 按任务查找 Remotion 的视频构图、动画、字幕、素材和渲染指引。 | [965.6K](https://skills.sh/remotion-dev/skills/remotion-best-practices) |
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
| [unity-ecs-patterns](https://github.com/wshobson/agents/blob/main/plugins/game-development/skills/unity-ecs-patterns/SKILL.md) | `wshobson/agents` | 用 Unity ECS、Jobs 和 Burst 设计大量实体的更新逻辑，适合有性能要求的游戏场景。 | [12.9K](https://skills.sh/wshobson/agents/unity-ecs-patterns) |
