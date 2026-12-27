---
name: superCoder-verification
description: superCoder 专用，由主入口路由或点名时用于正式验收证据核验。
---

# 正式验收

只核当前候选。组内推进不发起验收。组末逐项对照原目标、排除项、累计验证和全部变更范围。沿用已解析的产物目录，独立调用先读 `../superCoder/references/shared/artifact-root.md`。一次列清缺口并返回执行者，不派发、不修复、不改账、不递归调用执行或审计。

1. 核 Analysis Gate、授权、语义决策、路径与实际 diff。人工阻塞未解除不得验收。BUG 还要核当前人工确认的目标、方案、原请求回归和业务结果，见 `../superCoder-bug-root-cause/references/bug-root-cause.md`。
2. 已有设计发生变化时，核替代条款和保留约束。当前失败不能用历史成功抵消，范围外失败也要在业务摘要保留影响。对照当前源码、契约和测试检查真实命令、输出、环境、断言与未覆盖项。缺失、过期、跳过或失败均不能冒充通过。启用 Knowledge Trace 时核 validation_id、target_refs、command、result、evidence_ref、source_digest 及实际 Change、Claim 或 Module。
3. 核隔离审查身份、原始返回、范围与必修项关闭证据。目标完成还核 delivery_review 累计范围、报告摘要、零阻断和最终业务结果。同次审查可覆盖两个范围。LIGHT 在 light-task.md 内核对，无 CP5。
4. STANDARD / CONTROLLED 核独立 validation、报告及账本事实，最终目标另核 requirement-delivery-summary.md。按 `../superCoder/references/shared/state-automation.md` 在 CP5 前可只读检查 unit-evidence 或 goal-evidence。取得审计事实后由 CP5 裁决，执行者再写验收状态。

单元验收、目标完成与下一单元启动分开判断。STAGED_CHECK 等待启动不否定当前验收。GOAL_RESULT 不越过授权和依赖。只报告当前证据支持的结论。
