# 编码执行协议

本文件只用于 STANDARD / CONTROLLED。LIGHT 使用 light-execution.md，不继承下文三文件、完整来源链或 CP5 要求。新任务的机器状态和转换读取 `../../superCoder/references/shared/state-automation.md`；旧账本沿用兼容审计。

进入产品代码修改、执行恢复或验证时读取本文件和 artifact-model。启动从现有契约与状态恢复，不重新加载整份任务/Gate 模板；需要生成或修订具体结构时先索引模板章节，再只读所需小节。恢复/完成判断组合 ledger-audit；BUG 组合根因协议。

## 启动与恢复

既有方案调整或工作树切换时按 `../../superCoder/references/shared/design-history.md` 核受影响条款、实际版本与授权。冲突未解时不实施该部分，不覆盖旧版。

先按 advancement-mode 的“长任务如何收敛”核目标、非目标、验收和剩余差距。每次变更能说明对应哪条验收。已撤回方案不因审查建议复活。review_group 的中间单元验证后按 state-automation 从 VERIFYING 进入下一单元，不走下文独立验收、送审和 CP5。

先读取 `../../superCoder/references/shared/advancement-mode.md`，恢复推进模式、授权目标、确认边界、计划确认来源和下一单元启动确认。模式缺失按 STAGED_CHECK 处理，冲突先修复；`continuous_project` 不构成自动启动授权。

STANDARD / CONTROLLED 有界读取恢复状态、current-task、progress、gates、analysis/plan 和活动执行契约。活动契约通常是当前 MR；SINGLE_MR_PLAN 时是 Plan。不得从聊天记忆恢复。

current-task、progress、gates 的 stage、`stage_epoch` 和活动 MR 必须一致；不一致返回 `STATUS_CONSISTENCY_FAIL`。

## 阶段升级与完整单元边界

阶段授权消费 advancement-mode 协议的结论，不自行重新定义人工确认规则。STAGED_CHECK 每个完整任务/MR 验收后，保留当前单元 ACCEPTED，若有下一单元则写 WAITING_HUMAN_START，未取得该单元当前 revision 的人工启动确认不得启动。GOAL_RESULT 在授权目标内取得方案、依赖、review、验证和状态证据后自动进入下一单元，不等待重复确认。无下一单元时直接执行目标最终验收。

启动前重新对齐 Plan revision、契约输入输出、上游交付物和验证、路径与 Task 依赖；只有标记 DONE 而缺实际输出或新鲜证据不算依赖满足。正常启动等待与 BLOCKED_HUMAN_CONFIRMATION 分开记录。当前单元内的普通步骤无需逐次人工确认。

同时解析当前 MR 的 architecture_refs / contract_refs，核对有效 Plan 的整体结构、数据/API 骨架和权威公共定义的版本及实际交付条件。输入/Plan/共同契约发生实质变化时，按 `../../superCoder-planning/references/solution-design.md` 做受影响 MR 的修订检查，不能仅更新 based_on_plan_revision 或凭未来契约草案开始编码。

## pre-edit guard

修改产品代码前确认：当前阶段为 RUNNING；三文件 epoch 一致；Analysis Gate、计划确认、CP2/CP3 和活动执行契约 CP4 已通过；执行输入可用且交付输出可判定；受影响设计已按仓库技术栈转换为真实类型/方法、协议/Schema、存储定义、映射或关键控制流，引用与样例可解析、无未决名称/签名、实际架构变化审查无 `BLOCK`；Task 覆盖闭合且依赖图可解析；当前 Task 的 `design_refs` 均解析到真实 `DESIGN-###`，且任务卡包含修改点、当前/目标行为、实现定义、必须保持项、自主决策空间、并行判断、完成证据和失败处理；路径合规；注释计划已定位或 N/A 有理由；人工问题、语义决策和无来源负向约束为零；BUG 已有独立根因矩阵、已确认的修复映射与回归方案。`SINGLE_MR_PLAN` 还必须确认唯一交付单元、`execution_contract: true` 和稳定 `mr_id`，且不存在独立审批、owner、发布或回退边界。

机器字段必须明确记录 `analysis_gate: PASSED`、`analysis_state` 非 `BLOCKED_HUMAN_CONFIRMATION` / `HUMAN_INPUT_RECEIVED`、`blocking_question_count: 0`、`unresolved_semantic_decision_count: 0`、`unsupported_negative_constraint_count: 0`。字段缺失不得按零处理。

每次编辑仍核路径和授权。同一契约版本、路径集合与阶段下首次 guard 结论或结论变化才写入 `gates.md`，不创建独立 pre-edit 文件。任一失败只允许修复状态、补证据或请求必要确认。

BUG / 回归 / hotfix / 事故还须按根因协议核当前 `bug_target` 和 `fix_plan` 的真实人工确认，以及目标 → 入口绑定 → 根因 → 已确认方案 → Task → 用户原始请求验收映射；两种推进模式均在首次产品修改前检查。缺方案确认或只有 `AUTO_CHECKED` 时返回 PLAN_CONFIRMATION_REQUIRED，不得编码。目标或方案偏离先停止相关修改并记录 deviation；目标不变且方案正文未变的纠正可沿用确认。业务结果、验收、范围、方案步骤，或新证据落在已确认不改的入口上，必须修订目标并重新确认，不能当成等价实现或由自动 review 修复绕过。

## 变更与代码注释

修改前在当前任务/执行契约中列出每个文件/符号的输入、预期输出、目的、范围、风险和验证。执行者可自主选择不改变输出契约且不扩大范围的私有结构、局部算法、命名和等价实现；重要选择写入执行记录。超出接口、数据语义、架构、依赖、业务约束或路径边界时停止执行，更新 Plan/执行契约 revision 并重新复核。`SINGLE_MR_PLAN` 出现第二交付单元或独立边界时，先物化独立 MR。

非显然业务规则、边界/不变量、兼容方案、并发事务、安全性能、协议映射和复杂算法必须新增或更新解释“为什么/约束是什么”的注释。同步修正失真旧注释；禁止逐行复述、注释掉的死代码和无责任人的长期 TODO。纯配置、生成文件或自解释机械改动可 N/A，但必须在执行记录中说明理由。

## 执行与验证产物

送审与修复回审读取 `../../superCoder/references/shared/delivery-evidence.md`，核实际路径和 mandatory 场景，记录修复影响与证据失效范围。Task 闭合同时按 `../../superCoder/references/shared/recovery-layout.md` 核操作/执行索引和恢复引用；当前摘要覆盖更新，不追加历史流水。

- 仅在独立交付或组末验证通过后，执行者按 `skills/superCoder-review/references/vibe-coding-review.md` 合并送审。同一组不按文件、Task、MR、复查或恢复重派。
- 在 `records/<mr-id>-operations.md` 按同一 step_id 合并连续成功动作，保留 operation ID、变更文件、结果和证据引用。失败、重试、回退、授权变化分开保留。纯读取、重复检查、更新索引及记账本身不派生 operation。启用 Knowledge Trace 时保留原始事件与 parent/retry，不转抄事件正文。
- 执行总结写入 `records/<mr-id>-execution-record.md`，包含实际 diff、计划映射、范围检查、注释审计、偏差引用、验证引用和剩余风险。
- 验证命令、真实结果、覆盖范围、未执行原因和日志位置写入 `validation/<task-or-mr-id>-validation.md`。代码变化后旧验证失效。
- 发生真实偏差时创建 `deviations/<id>.md`；无偏差不创建占位文件。

## Gate 与回写

最终送审一次覆盖当前单元与需求累计变更，分别绑定 review 和 delivery_review。仅有逐 MR 结论不足以代替累计覆盖。验证、审计和 CP5 仅核证据，不重复派发。未解决必修项不得验收。

Startup、pre-edit、Change Plan、Path、Validation、状态回写和 CP4/CP5 的结论仅在输入或裁决变化时追加到 `gates.md`，引用对应 analysis/Plan/执行契约/operation/execution/validation ID。复杂 findings、显式 review 或正式审批仍生成 `reviews/*.md`。

新账本用 coder_state.py transition 串行更新状态投影，旧账本走兼容审计。只在执行边界、证据变化、阻塞或交接时更新受影响的正文，按 recovery-layout 引用。读回、对账和更新引用不再触发回写。

声明完成前必须确认新鲜验证、实际 diff review、blocker 为零、执行契约/Plan/实际 diff 一致、注释审计完成、CP5 通过、恢复产物可继续；需求整体完成时更新 `requirement-delivery-summary.md`。当前单元验收不等于目标整体完成；STAGED_CHECK 的下一单元启动另行消费人工确认，GOAL_RESULT 继续完成剩余授权单元。

命令输出必须有界；不得默认破坏性回滚、暴露密钥或把临时值写成产品默认。启用 Knowledge Trace 时，operation 记录包含 activity/run/event/actor、versioned I/O、parent/retry；DONE Task 通过 `step_id` 关联 actual Change 和验证证据。
