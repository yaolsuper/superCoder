---
name: superCoder
description: 开发实施计划、MR 拆分、BUG 修复、代码交付与 .coder 恢复。普通独立 review、产品探索和单纯跑测试不触发。
---

# superCoder

先判断用户要的结果。普通 code review 交宿主，产品研究、PRD/spec 优化默认退出。显式指定 superCoder 的需求分析走规划。维护本包只改相关文件和测试，不建开发账本。

需要人工决定时按 `references/shared/leader-confirmation.md`，只问未决事项。用业务语言说明影响，同一单元合并问一次。

## 先分流

1. 已关联账本、恢复、待确认或项目要求审计时沿用原约束。访问账本前按 `references/shared/artifact-root.md` 解析用户指定目录、workspace.artifact_root 或仓库 .coder。询问历史、复现或提出方案时按 `references/shared/design-history.md` 核相关历史。先声明现行规则，调整前提醒差异与影响。
2. 单纯读代码、解释、诊断或运行检查直接答复证据和局限，不建账、不派审、不宣称正式验收。明确要求正式分析、审查或交付时走下表。
3. 新任务仅在目标明确、授权充分、局部可逆、低风险、一次能验证且无需恢复/审计时直接执行。例如文案、局部样式、补充已有行为的测试。先核目标、路径和验收，改后看实际 diff、执行针对性检查并报告结果。到此结束，不加载子技能、不写 .coder、不自动 review。
4. BUG/回归/事故、权限、安全、接口、数据、架构、依赖、迁移、多 MR、提交或发布判断均排除直接执行。发现上述风险、范围扩大、关键语义不明或未解释失败时停止相关修改，保留已有事实，转正式流程。不得绕过人工阻塞或用直接执行替旧任务补验收。

## 正式流程

LIGHT 用于需留痕的单轮小任务，单文件 light-task.md。STANDARD 用于跨轮或中等风险。CONTROLLED 用于高风险、多 MR、BUG、迁移及发布裁决。新账本用 `references/shared/state-automation.md`，旧账本不自动迁移。默认中文，新项目 ID 以创建日 YYYYMMDD- 开头。推进按 `references/shared/advancement-mode.md`，默认 STAGED_CHECK，GOAL_RESULT 只在已有授权内推进。

只加载当前动作对应的入口和适用章节。按 SKILL.md 的真实路径（先解析软链接）定位相邻子技能，即使未注册也可按文件读取。skills/ 从包根解析，其他相对路径按所在文件解析。缺必需资源返回 SKILL_RESOURCE_BLOCKED。已读且未变化的规则直接复用，跨引用只取所需事实，不递归启动流程。

| 当前动作 | 入口 |
|---|---|
| 开发分析、方案、计划、MR 拆分 | `../superCoder-planning/SKILL.md` |
| BUG、hotfix、事故修复，先溯源，改代码前人工确认目标和方案版本 | `../superCoder-bug-root-cause/SKILL.md` |
| 恢复、账本冲突、下一 MR、提交范围 | `../superCoder-ledger-audit/SKILL.md` |
| 已授权实现、路径守卫、测试及组织送审 | `../superCoder-execution/SKILL.md` |
| 正式 CP 判定 | `../superCoder-checkpoint/SKILL.md` |
| 显式 superCoder review 或执行者送审 | `../superCoder-review/SKILL.md` |
| 正式验收，核当前验证与审查证据 | `../superCoder-verification/SKILL.md` |
| 需求关联或最终落地摘要 | `../superCoder-requirement-traceability/SKILL.md` |

BLOCKED_HUMAN_CONFIRMATION 只允许调查、澄清或取消。显式回答后先回 ANALYZING 重核 Analysis Gate。关键未知项按 `references/shared/human-confirmation-gate.md` 先查证据，不从字段类型推断业务限制。

长任务先固定目标、非目标与验收。恢复和修复只处理未达标项，不扩展建议。CP2/3/4 不逐项派审。

普通长任务按目标合并送审，见 `references/shared/advancement-mode.md`。验证后初审一次，最多一次差异回审。无进展停止，达标即交付。
