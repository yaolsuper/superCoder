# superCoder

> 开发执行协议技能 — 让 AI 编码可追踪、可审计、可验证

## 如何选择流程

| 请求 | 默认动作 | 自动审查 |
|---|---|---|
| 解释、只读排查、单跑测试 | 直接报告证据与局限 | 无 |
| 新的局部低风险改动，如调整按钮文案 | 核范围、改动、检查 diff、验证，无需建账 | 无 |
| 有留痕要求的单轮低风险改动 | LIGHT 单文件 | 合并单元和整体审查 |
| 跨轮、中等风险 | STANDARD 可恢复交付 | 完整单元验证后送审 |
| BUG、事故、迁移、多 MR、高风险或发布裁决 | CONTROLLED，BUG 修改前须溯源并确认目标和修复方案 | 保留独立审查和相应门禁 |

已经关联账本、待确认、指定审计或涉及接口、数据、依赖、架构、权限的任务不能走直接改动。单纯咨询不构成正式验收。普通独立 code review 交宿主处理。产品研究和 spec 优化仅在显式指定时进入 superCoder。

## 按需挂载

- 宿主支持目录软链接且可读取本地完整仓库时，将 `mount/` 作为技能搜索根，或仅注册解析后的 `skills/superCoder/`。仅主入口参与发现，按真实路径访问同仓的子协议。保留完整仓库，勿单独复制主目录。
- 需要直接点名各子技能、宿主不跟随软链接或限制跨目录访问时，继续挂载 `skills/`。两种目录选一个，避免重复发现。
- Cursor 按 [钩子配置](hooks/hooks-cursor.json) 仅注入路由提示。旧版 Read 钩子保留兼容，不再修改读取范围。

## 遇到既有设计

先说清哪条规则在哪个服务生效、当初为何这样做。拟改变它时，先说明影响与保留项，保留前版和决策来源。遇到“以前修过怎么又发生”，对照历史方案范围、失败记录、当前代码和现场，不把不同故障合并成一次回归。详见[历史设计与变更提醒](skills/superCoder/references/shared/design-history.md)。

## 长任务如何结束

先写明要交付的结果、不做的事和验收办法。恢复时只补剩余缺口，已撤回的方案和范围外建议不另开任务。常规功能在同一目标下先按 Task 推进。目标结果模式下，确需多个 MR 且没有独立交付风险时，可按[状态协议](skills/superCoder/references/shared/state-automation.md)合并审查。中间单元逐个验证，最后一次核全部变更。分阶段人工启动、高风险和独立放行保留原边界。

## 正式交付如何减少重复

- 同一 Step 的连续成功动作合并记录。失败、重试、回退和授权变化保留。只更新发生变化的事实，记录本身不再生成记录。只增加 epoch 的转换通过守卫后返回原状态。
- 执行者统一送审。最后一个单元与需求整体共用一次派发、一个报告，分别核范围与摘要。普通方案不逐项派审。每个独立交付或合并组一次自动初审，最多一次差异回审。仍有必修项时停止自动派发，给出未完成项与恢复条件。
- 审计只提供事实，CP5 作裁决。需要提前查证据时使用 `check --action unit-evidence` 或 `goal-evidence`，二者均不放行。验收后再按授权决定是否启动下一单元。

设计对照、实测数据与验证范围见 [流程优化记录](tests/skill-behavior/results/2026-12-27-workflow.md)。

## 版本

**v2.1** — 当前版本，在 v2.0 执行协议上增加 CLI-first Requirement Knowledge Card、Product Tree、派生索引、执行血缘与最终需求图。

模块边界见 [skills/superCoder/references/shared/index.md](skills/superCoder/references/shared/index.md)。

## 核心机制

### 执行链

正式交付按当前阶段进入以下流程。

```
development analysis → delivery plan → optional MR split → execution → verification
```

每个阶段有独立门禁，但不再机械生成独立文件。Bug 修复无证据豁免，单一修复单元不复制产物。

开发输入可以是 spec.md、prd.md 或需求描述，保留来源并核对当前系统，不要求先补齐产品文档。STANDARD / CONTROLLED 的 Plan 明确受影响服务的当前/目标结构、功能模块职责、变更关系、数据库/DDL 与 API 输入输出骨架、公共契约和实施顺序；MR 展开完整局部 API/DDL、代码设计与 Tasks。共同契约有唯一权威定义，设计变化按影响重新检查。详见 [方案分层协议](skills/superCoder-planning/references/solution-design.md) 和 [Plan 模板](skills/superCoder/assets/templates/implementation-plan.md)。LIGHT 不套用完整架构模板。

### Gate-first 融合

执行者在末单元验证通过后统一发起 [Vibe Coding Code Review](skills/superCoder-review/references/vibe-coding-review.md)，检查本需求累计变更。STANDARD / CONTROLLED 将正式报告写入 reviews，Gate 与执行/验证账本引用报告及 finding 修复证据；LIGHT 在 light-task.md 内联记录。授权范围内确认缺陷自动修复，受影响验证与回审闭合后再声明目标完成。最终状态必须绑定 delivery_review 的累计文件与报告摘要；原生 review 可作引擎，不能替代落账与修复闭环。

所有代码/方案 Review 与修复回审都由每轮新建的隔离 subAgent 执行，只收必要原始需求、契约、候选与真实证据，不继承实现者对话/推导。父 Agent 修复并落账，新 subAgent 回审；不可派发或没有真实返回时不以自审放行。单元与整体 review 均绑定真实 reviewer/implementer 身份、fork_none 上下文与派发引用。

STANDARD / CONTROLLED 的 analysis、plan、执行契约、current-task、progress、handoff/context/task-state、operations、execution record、validation 和需求落地摘要全部保留。执行契约通常是独立 MR；仅当 BUG 根因与 Plan 已明确、只有一个不可再拆 MR 且无需独立审批时，Plan 可直接承担 MR 契约，避免 Plan/MR 重复。Gate 内容仍统一融合到 `gates.md`。

### 推进模式与阶段升级

推进模式默认使用**阶段开发检查**，与 LIGHT / STANDARD / CONTROLLED 风险模式、单 MR / 连续项目执行范围分别记录。

| 推进模式 | 配置值 | 完整任务或 MR 验收后的动作 |
|---|---|---|
| 阶段开发检查 | `STAGED_CHECK`（默认） | 展示结果和下一单元范围，等待人工确认启动下一单元 |
| 目标结果 | `GOAL_RESULT` | 自动完成方案检查、依赖对齐、代码 review、验证，检查通过后自动启动后续授权单元，直到目标验收 |

```yaml
execution_policy:
  advancement_mode: "STAGED_CHECK" # 或 GOAL_RESULT
  confirmation_unit: "mr" # 有 MR 时按完整 MR，无 MR 时按完整任务；可显式改为 task
```

用户当前明确选择优先于已有账本、项目配置和默认值。可直接说“使用阶段开发检查模式，每个 MR 完成后等我确认”或“使用目标结果模式，自动完成这个目标”。仅请求计划时仍止于计划；配置不扩大任务授权。

两种模式都保留质量门禁。STAGED_CHECK 的启动确认绑定具体单元及 revision；正常等待记为 WAITING_HUMAN_START，不影响当前单元已验收状态。GOAL_RESULT 的非 BUG 计划确认记录 AUTO_CHECKED 与检查证据，不伪造人工批准。BUG 修复仍须显式确认当前方案后才能改代码。阶段升级还必须满足账本一致性和适用的 Gate；含糊“继续”不能绕过人工等待点。

详细规则见 [开发推进模式](skills/superCoder/references/shared/advancement-mode.md)。

新任务使用 [账本状态 CLI](skills/superCoder/references/shared/state-automation.md) 进行路径/编辑/验收检查和串行阶段转换；gates 是机器状态权威，其他状态块由脚本同步。跨文件写入使用中断 journal 和 recover，不声称文件系统天然支持三文件原子更新。旧账本按兼容审计处理，不自动覆盖。

LIGHT 使用一个 light-task.md 保存分析、范围、review、验证与最终结果；不要求独立 MR、三文件、validation 文件或 CP5。STANDARD / CONTROLLED 的最终业务摘要始终保留，Knowledge Trace 只控制知识卡与关联图。

### 检查点体系

6 个检查点层级守护产出质量：

| 级别 | 名称 | 作用 |
|------|------|------|
| CP0 | 输入完整性 | 阻断文档生成 |
| CP1 | 大纲结构与依赖 | 阻断正文生成 |
| CP2 | 单产出物质量 | 独立工件审查 |
| CP3 | 链路一致性 | 分析→方案→MR 链路校验 |
| CP4 | 执行步骤守卫 | 阻断产品代码修改 |
| CP5 | 最终交付门 | 交付验收 |

### Generator / Reviewer / Fixer 三角色分离

| 角色 | 职责 | 禁令 |
|------|------|------|
| Generator | 仅基于输入材料生成，不凭空发明 | 不确定项标"待确认" |
| Reviewer | 仅审查，不重写 | 输出 FAIL / CONDITIONAL_PASS / PASS |
| Fixer | 仅修复标记的 Issues，不扩展范围 | 不全量重写，等待 Reviewer 复审 |

## 指定产物目录与 worktree 共享

在每个代码仓库 / worktree 根目录的 `.coder-config.yaml` 中设置：

```yaml
workspace:
  artifact_root: "/workspace/app-ledger/.coder"
  artifact_allowed_paths:
    - "/workspace/app-ledger/.coder/**"
```

此路径就是产物根目录，项目写入其 `<development_project_id>/` 子目录，不再追加 `.coder`。多个 worktree 使用同一绝对路径即可共享未纳入 Git 的账本。未配置时仍使用当前仓库的 `.coder`；相对路径基于当前 worktree 根目录解析。也可在任务中直接指定目录覆盖配置。

技能读取配置后，知识 CLI 的每个命令都传入 `--artifact-root`；CLI 不自行读取 YAML。恢复时沿用目录和项目 ID，同一项目串行写入。详细规则见 [产物根目录协议](skills/superCoder/references/shared/artifact-root.md)。

## .coder 目录结构

所有执行产出物默认存放于 `.coder/<development_project_id>/`，可通过 `workspace.artifact_root` 指定替代根目录。新项目默认结构：

```
.coder/<dev_id>/
  ├── analysis/                 # 开发分析 / 根因证据
  ├── plans/                    # 实施计划
  ├── mrs/                      # 每个 MR 的执行边界
  ├── coder-current-task.md     # 当前执行契约
  ├── project-progress.md       # 项目进度
  ├── gates.md                  # 融合 Gate / Checkpoint 状态与历史
  ├── handoff.md                # 跨轮次恢复
  ├── context-summary.md        # 上下文摘要
  ├── task-state.md             # 任务状态
  ├── records/                  # operations 与 execution record
  ├── validation/               # 独立验证记录
  ├── deviations/               # 仅真实偏差
  ├── reviews/                  # 仅正式复核或复杂 findings
  └── requirement-delivery-summary.md
```

新建项目的 `development_project_id` 基础名称优先级：任务/MR 合约字段 → `.coder-config.yaml` workspace 字段 → `.coder-config.yaml` project.name → 仓库目录名。生成时规范化为 `<YYYYMMDD>-<base-name>`，日期在最前；禁止 `<base-name>-YYYYMMDD`。带日期的新建产物文件名同样以 `YYYYMMDD-` 开头。已有项目原样沿用既有 ID，不跨日重命名，也不为了把日期挪到前面而改名。

## 正式任务恢复与验收

```
① 从 handoff/context/task-state、current-task、progress、gates 和当前 MR 恢复
② 启动门与 pre-edit guard
③ 仅当状态有变化时执行转换
④ 路径守卫与实施
⑤ 检查 diff、验证、合并送审
⑥ 核现有证据、CP5 裁决、更新验收状态
```

## 项目配置

完整配置示例见 [skills/superCoder/config/coder-config-example.yaml](skills/superCoder/config/coder-config-example.yaml)，涵盖：

- 项目与工作空间配置
- 上下文加载策略
- 命令输出边界规则
- 审查配置
- 路径守卫规则（`allowed_paths` / `forbidden_paths`）
- 验证命令（构建、单元测试、lint、格式化、集成测试）
- Docker / 技术栈 / 数据库 / CI/CD 配置
- 偏差处理策略（重试、回滚、升级）
- 日志 / 扩展钩子 / 自定义验证器 / 文档路径

## 目录结构

```
superCoder/
  ├── README.md                       # 本文件
  ├── LICENSE                         # MIT License
  ├── skills/                         # Skill Pack 薄入口
  │   ├── superCoder/                 # 主入口与随包分发的公共资源
  │   │   ├── agents/                 # UI / harness metadata
  │   │   ├── assets/                 # 模板和示例
  │   │   ├── config/                 # 配置示例与模块映射
  │   │   ├── references/shared/      # 术语、决策契约和模块索引
  │   │   └── scripts/                # 标准库校验工具
  │   ├── superCoder-planning/        # 分析、计划、MR 拆分
  │   ├── superCoder-bug-root-cause/  # BUG / 热修根因证据链
  │   ├── superCoder-ledger-audit/    # .coder 状态账本审计
  │   ├── superCoder-execution/       # 编码执行与恢复
  │   ├── superCoder-checkpoint/      # CP0-CP5
  │   ├── superCoder-review/          # 显式 superCoder review
  │   ├── superCoder-requirement-traceability/ # 需求落地与历史关联
  │   └── superCoder-verification/    # 完成前新鲜验证证据
  ├── harness/                        # 跨 harness 分发映射
  │   ├── app-agent/
  │   ├── opencode/
  │   ├── ops-agent/
  │   ├── deepseek/
  │   ├── glm/
  │   └── cursor-grok/              # 指向 hooks，本身不被自动加载
  ├── hooks/                          # Cursor sessionStart 注入与协议 Read 去 limit
  └── tests/skill-behavior/           # 行为压力测试规格、runner 与 RED/GREEN 结果
```

`skills/*/SKILL.md` 只做薄 wrapper 和路由，不复制大段协议正文；详细规则由各子技能的 `references/` 承载。公共术语、模板和配置随主技能分发，统一位于 `skills/superCoder/`。

## 关键约束

- **Markdown 驱动状态**：阶段状态由 current-task、progress、gates 共同约束，恢复由 handoff/context/task-state 承担；聊天历史、IDE TODO、模型记忆仅为临时提示。
- **路径守卫**：每次文件修改必须校验 `allowed_paths` / `forbidden_paths` / `artifact_allowed_paths`。
- **命令输出边界**：禁止无界查询（无过滤的 `git diff`、`docker logs -f`、`cat <大文件>`、`grep -R`、`find`）。
- **本地测试值保护**：本地测试地址、临时端口、个人 IP、一次性验证值不得写入产品配置默认值或兜底值。
- **代码注释审计**：非显然业务规则、边界、不变量、兼容方案及复杂约束必须有解释意图的注释；修改实现时同步修正或删除失真注释，禁止逐行复述代码凑数。
- **Bug 修复无证据豁免**：必须有根因 analysis、修复 Plan、执行契约、execution record 和 validation；符合 `SINGLE_MR_PLAN` 时只省略内容等价的 fix MR，未发生偏差时不创建 deviation。

## 快速开始

1. 如需自定义正式流程，在项目根目录创建 `.coder-config.yaml`（参考 [skills/superCoder/config/coder-config-example.yaml](skills/superCoder/config/coder-config-example.yaml)）
2. 提出开发实施计划、MR 拆分、BUG 修复或代码实现请求，技能会在 code delivery 阶段自动触发；产品需求/spec 分析需显式指定 superCoder 才由本技能接管
3. 正式任务产出物写入 `<artifact_base>/<development_project_id>/`（默认 `.coder`）
4. 通过检查点门和验收决策逐步推进

## v2.1 Knowledge Trace

启用后，完成任务会形成 `.coder/<development_project_id>/requirement-knowledge-card.md`，长期产品模块位于 `.coder/_knowledge/product-modules/`，`.coder/_index/` 仅是可删除重建的查询投影。vibe coding 工具统一调用：

```bash
python3 skills/superCoder/scripts/coder_knowledge.py locate --repo . --project-id <id>
python3 skills/superCoder/scripts/coder_knowledge.py metadata --repo . --project-id <id>
python3 skills/superCoder/scripts/coder_knowledge.py section --repo . --project-id <id> --section changes
python3 skills/superCoder/scripts/coder_knowledge.py rebuild-index --repo .
```

配置 `knowledge_trace.mode` 默认为 `disabled`；新 STANDARD/CONTROLLED 项目可选 `opt_in`，验证迁移后才改 `required`。`repository_id` 必须显式配置。v2.0/legacy 项目保持 `read_only`，不会强制回填；迁移需显式生成 Card、校验、重建索引。该模型是对 PROV/CAE/OSLC/Digital Thread/OpenLineage 的可映射子集，不宣称完整标准兼容。

## 许可

MIT License — Copyright 2026 yaolsuper
