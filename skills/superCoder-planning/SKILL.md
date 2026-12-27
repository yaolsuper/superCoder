---
name: superCoder-planning
description: superCoder 专用，由主入口路由或点名时用于实施分析、计划与 MR 设计。
---

# superCoder 规划

本可组合技能用于开发实现分析、实施计划、迁移评估和 MR 拆分。它只负责规划行为，不执行产品代码修改。产品需求或 spec 优化默认由产品分析技能处理；仅当用户或上游启动技能显式指定 `superCoder` 时，本技能才保留并执行该阶段的需求分析能力。

## 执行产物位置

创建、读取或恢复账本前，读取 `../superCoder/references/shared/artifact-root.md` 并解析产物根目录；本技能所有 `.coder` 路径均按该规则替换。

## 按当前动作读取

只取适用章节，已核过的相同版本直接复用。引用其他协议不触发其工作流。

- `../superCoder/references/shared/advancement-mode.md`：选择/恢复推进模式、目标授权和计划确认来源
- STANDARD / CONTROLLED 读取 `references/planning.md`；LIGHT 读取 `../superCoder-execution/references/light-execution.md`，用 light-task.md 内的分析/方案小节完成当前请求
- STANDARD / CONTROLLED 分析、方案或 MR 设计读取 `references/solution-design.md`；生成 Plan 时按需读取 `../superCoder/assets/templates/implementation-plan.md`，整体架构/公共契约在 Plan，详细设计在 MR
- 选择和生成产物前读取 `../superCoder/references/shared/artifact-model.md`
- 存在关键未知项、证据冲突或高影响语义决策时读取 human-confirmation-gate；LIGHT 不为不存在的问题加载全套确认模板
- 生成阻塞问题、Scan Activity、Source Point、Evidence Gap 或 Decision 时读取 `../superCoder/assets/templates/human-confirmation.md`
- 需要正式产物复核或 CP0-CP3 时读取 `../superCoder-checkpoint/references/checkpoint.md`
- 生成任务/MR 和融合 Gate 时读取 `../superCoder/assets/templates/task-and-mr.md`、`../superCoder/assets/templates/gates.md`
- 需要术语或 `development_project_id` 规则时读取 `../superCoder/references/shared/glossary.md`
- 提方案前按 `../superCoder/references/shared/design-history.md` 核既有方案和历史失败。沿用即声明，替代先提醒，保留旧版。
- 新需求需要发现或判断历史关联需求时读取 `../superCoder-requirement-traceability/references/requirement-traceability.md`
- 仅当任务是 BUG / defect / regression / incident / hotfix / P0-P2 时读取 `../superCoder-bug-root-cause/references/bug-root-cause.md`

## 方案审查边界

先按 advancement-mode 固定原目标、非目标与可验证的完成条件。普通方案检查不派审，不按技术步骤拆出独立审批。确需派审或恢复前先读 `../superCoder-checkpoint/references/checkpoint.md` 的“方案审查何时结束”。同目标单元跨 CP2/3/4 共用初审和一次差异回审。只收到确认或启动指令时核绑定，不重开方案审查。方案列出可判定测试方法，实施阶段再交实测。冻结方案不写动态状态。

## 启动门禁

- 进入本技能后先按风险模式读取 planning.md 或 light-execution.md，再生成产物或判断；LIGHT 不加载完整 MR/Gate 模板。
- 若 `references/planning.md` 中要求读取共享资源，只能读取主技能目录 `../superCoder/...` 下的资源；资源加载失败时停止为 `SKILL_RESOURCE_BLOCKED`，不得手搓替代模板继续。
- 对已进入 superCoder 的“开发分析 / 实施评估 / 技术排查”任务，默认进入文件化 ANALYSIS 或 ANALYSIS_AND_PLANNING；不得只查代码并在聊天里给结论。
- 泛化的“分析 / 调研 / 评估”以及 PRD、产品 spec 优化不构成本技能的自动触发信号；没有显式 superCoder 指定且尚未进入 code delivery 时，应交还产品分析技能。
- 进入计划生成前必须确认 Analysis Gate 已通过；扫描不完整或存在未解决 `BLOCKING` 问题时停在 `BLOCKED_HUMAN_CONFIRMATION`，不得生成计划草案。
- 若用户明确要求轻量口头答复，最终回复必须标记这是非账本分析，并说明没有创建 `.coder` 产物；不得输出 readiness、提交范围、完成态或下一 MR 可执行判断。

## 职责

- 为用户开发任务建立或更新最小充分的 `.coder/<development_project_id>/` 规划产物。新建项目目录必须是 `YYYYMMDD-<base-name>`，日期在最前；禁止 `<base-name>-YYYYMMDD`。已有目录原样沿用。
- 保留来源链路：analysis -> implementation plan -> 执行契约 -> task。
- 支持 spec.md、prd.md 或需求描述作为输入，保留来源并核对现状；在 Plan 明确架构变化、模块职责和跨 MR 契约，不要求补齐产品文档或重复生成 ADD/LLD/DBD。
- 阶段开发检查模式按推进协议等待计划确认；目标结果模式在已授权实施范围内通过方案 CP2 后自动确认，记录 `AUTO_CHECKED`，生成执行契约后再运行 CP3/CP4，不伪造人工批准。BUG、回归、hotfix 和事故的修复方案不使用自动确认，须显式确认后才能改产品代码。
- 只基于已通过的分析和计划证据拆分 MR 范围。
- 将不确定性记录为 blocker 或待确认项，而不是编造事实。
- 在询问用户前优先扫描任务相关系统证据，并为每个阻塞问题保留 Source Point 或 Evidence Gap。
- 对集合字段、单复数文案、相似能力复用和跨节点汇总执行语义维度审计；禁止用数据形状推断业务基数。
- 对新增负向约束执行来源审计；高影响约束无权威来源或人工 Decision 时阻断规划。
- 将显式人工答案持久化为 Decision，并通过重新分析恢复流程。
- STANDARD / CONTROLLED 保留开发与恢复产物，普通 Gate/CP 融合到 gates.md；LIGHT 的分析、方案与结果保留在 light-task.md。

## 禁止事项

- 修改产品代码。
- 生成执行记录。
- 将含糊的 “continue” 当作计划批准。
- 未路由到 `superCoder-bug-root-cause` 就为 BUG / hotfix 生成 fix MR 内容。
- 在缺少必需账本和 checkpoint 证据时，将 `can_start_next: true` 或等价 readiness 标记为真。
