# Checkpoint 协议

Checkpoint 判断输入、产物、来源链路、执行 readiness 和交付质量。普通 Gate/CP 结论统一落到 `gates.md`；它不替代被审的开发流程产物。

| CP | 判断 |
|---|---|
| CP0 | 输入是否足以开始当前产物 |
| CP1 | 结构、依赖和生成顺序是否合理 |
| CP2 | 单个 analysis/Plan/执行契约/执行产物是否有证据、完整且目标对齐 |
| CP3 | analysis → plan → 执行契约映射是否闭合；单 BUG MR 内联条件是否成立 |
| CP4 | 当前 MR/Task 的覆盖闭合、实现定义、路径/符号、依赖图、并行条件、自主决策边界、注释、验证和实际 diff 是否可执行/可继续 |
| CP5 | 新鲜验证、账本、剩余风险和交付判断是否一致 |

只运行当前决策需要的 Checkpoint，不机械执行全套。

## 方案审查何时结束

- 普通功能计划只核对事实，不自动派独立审查。高风险、BUG、项目要求或显式请求才派审。组内中间验证无需 CP5，交付时累计裁决。
- 同一目标的方案跨 MR 共享一次方案初审和最多一次差异回审。按原报告和派发引用计数。改 revision、补确认、恢复会话、切换 CP 或收到启动指令都不重置次数。先查在审或已返回的结果，禁止重复派发。历史已超限时保留有效结论，只处理具体未解项。
- 已有设计变化时核前版来源、被替代条款、影响提醒、批准依据和保留项。只消费现有证据，不为历史对照增派审查。
- 初审一次列齐影响当前动作的缺口。CP2 同时预检已存在的设计、路径和测试方案。确认后再正式判 CP3 映射与 CP4 可执行性。二者可复用已覆盖的独立审查，新增执行内容合并检查，只在确需独立复核时用剩余差异回审。禁止提前签发 CP3/CP4 或把单一 CP 的 PASS 复制到其他 CP。
- 启动只核授权、目标与方案摘要、受影响代码/依赖差异、路径和已关闭项。HEAD 移动先查相关差异。仅状态、引用、确认或无关文件变化由执行者对账一次，不改 Plan、不再派发。证据丢失或被改写不能推定有效。
- 每个必修项说明违反哪条来源、实际反例或缺失事实、阻断什么动作和可验证的关闭条件。按机制和关闭条件去重，保留原 ID。回审只核未闭合项、差异及其影响。真实新阻断仍报告。无进展或次数耗尽且仍有必修项时，返回 BLOCKED 和最小解除条件，停止自动改版、重派及重复索要确认。只有明确重新授权且有新事实才恢复。
- 方案阶段只要求可实施、可证伪的验证设计。检查观测点、固定初态、触发配置、对照、预期失败及修复后断言。若选错指标或分支不可达导致无法判定验收，须修正设计。可在测试中落实的 fixture 隔离、构造细节和真实运行结果交给具体 Task，注明最迟验证点，不以缺实施后证据阻止实施。已知错误的验收标准不能延期。
- 仅有无关建议时 PASS 并保留观察项。真实条件未满足时仅允许明确不依赖该条件的动作。不得把 CONDITIONAL_PASS 改写成机器 PASS。缺启动授权单独等待，不判方案失败。

涉及开发输入、整体方案或 MR 设计对齐时，读取 `../../superCoder-planning/references/solution-design.md` 的检查与修订规则。CP2 检查 Plan 整体架构/变更关系、实际数据/API 骨架与实施可行性；CP3 检查需求/分析 → ARCH/公共契约 → MR 的映射和版本；CP4 检查当前 MR 详细设计与上游约束、已交付依赖一致。分别缺失骨架或存在映射/契约冲突时返回 `SOLUTION_DESIGN_REQUIRED` / `PLAN_MR_DESIGN_MISMATCH`，不能只用“文档齐全”放行。

阶段授权读取 `../../superCoder/references/shared/advancement-mode.md`。STAGED_CHECK 的人工确认与 GOAL_RESULT 的自动方案/依赖检查均须有明确来源，自动检查不能伪装成人工批准；WAITING_HUMAN_START 只限制下一单元启动，不否定当前单元验收。

`gates.md` 保存当前摘要和 append-only 决策记录。每条至少包含 `gate_id`、类型、被审 artifact ID/revision、checklist、结论、Blocker/Major/Minor、finding/evidence 引用和允许动作。冻结产物通过 gates 单向关联，不回写已绑定摘要的正文。

不再独立生成 checkpoint-status、单独 Gate 文件或无 findings 的 CP review。复杂 findings、显式 superCoder review、角色分离或正式发布审批保留 `reviews/*.md` 并由 Gate 引用。

- 任一 blocker 或证据不足均为 FAIL，禁止下游动作。
- Analysis Gate 未通过不得生成 plan；plan 未按所选推进模式确认或方案 CP2 未通过不得生成执行契约；执行契约生成后 CP3 未通过不得激活，CP4 未通过不得执行。BUG 修复方案必须显式人工确认，不得用 `AUTO_CHECKED` 进入编码。不得以尚不存在的执行契约要求完整来源链 CP3 预先通过。
- Task 依赖未满足、路径越界或 CP4 未通过不得修改代码。
- 执行输入缺失、交付输出不可判定、Task 覆盖不闭合，或当前 Task 缺少修改点、当前/目标行为、实现定义、必须保持项、自主决策空间、依赖、并行判断、完成证据和失败处理时，CP4 必须 FAIL。
- Task 仅写“创建类”“修改方法”“完成适配”，或者关键业务规则、数据流、失败语义与副作用仍需执行者猜测时，返回 `TASK_IMPLEMENTATION_DEFINITION_REQUIRED`。
- 受影响代码仍以需求描述代替目标语言类型/签名、协议/Schema、存储定义、映射或关键控制流，存在不可解析引用、协议样例不一致、未决真实名称/签名，或实际架构变化审查为 `BLOCK` 时，返回 `CODE_DESIGN_CONTRACT_REQUIRED`。不得以缺少固定对象属性为由阻塞；Task 缺少对应 `DESIGN-###` 引用或静默改写设计时不得执行。
- 并行只在依赖完成、修改文件不冲突且不共享可变状态时成立；实现选择改变公开契约、数据语义、依赖、架构、业务约束或允许路径时必须停止并重新规划。
- CP4 核对计划注释点、失真旧注释和凑数注释；非显然逻辑无解释必须 FAIL。
- BUG 的 CP2 核对原始输入、预期来源、保持条件/验收目标、全部写入入口的绑定和独立根因矩阵；用户操作仅有方法名推断，或据此把其他入口写成非目标时，CP2 必须 FAIL。CP4 核当前目标与当前修复方案的显式人工确认、当轮确认清单中的入口/非目标、fix 执行契约与目标条目映射。CP5 核用户原始请求或其已绑定的同一方法与路径被重放，业务结果与保持条件及独立复核；其他入口的单测不能代替。新证据落在已确认不改的入口上时按范围修订处理，不得记为等价实现。按 BUG 协议判断目标或方案偏离，缺目标确认/绑定过期分别返回 BUG_TARGET_CONFIRMATION_REQUIRED / BUG_TARGET_STALE，缺方案确认或自动检查代替返回 PLAN_CONFIRMATION_REQUIRED，方案变化返回 PLAN_CONFIRMATION_STALE，根因文件缺失或与目标/方案混用返回 ROOT_CAUSE_REQUIRED；GOAL_RESULT 不豁免。
- 人工问题关联 Source Point/Evidence Gap；状态为 `HUMAN_INPUT_RECEIVED` 时先返回分析，不得直接进入 planning/execution。
- 无来源负向约束返回 `NEGATIVE_CONSTRAINT_SOURCE_MISSING` 并阻断下游。
- CP4 不替代 CP5；完成、发布、提交范围或独立验收后启动下一 MR 前结合 Ledger Audit 和新鲜验证。
- 目标结果模式自动推进前核对方案检查、依赖对齐、实际 diff review、修复后的新鲜验证与授权范围；阶段开发检查模式在相同质量要求之外核对下一完整单元的人工启动确认。

CP5 确认阶段产物完整，current-task/progress/gates epoch 一致，analysis/plan/执行契约/实际 diff 闭合，operations/execution/validation 新鲜，blocker 为零，注释审计完成，恢复产物一致。`SINGLE_MR_PLAN` 必须确认没有等价 MR 双写且例外条件持续成立。

目标最终 CP5 还须按 `../../superCoder-review/references/vibe-coding-review.md` 核整体累计审查报告、delivery_review 当前绑定、必修缺陷关闭及修复后的验证/回审；逐 MR PASS、报告存在或状态 CLI PASS 不能代替内容/覆盖判断。缺失返回 DELIVERY_REVIEW_REQUIRED，未关闭项返回 DELIVERY_REVIEW_OPEN，阻断目标完成而不虚改其他已验收单元。

所有 review 结论核实际 subAgent 派发与独立上下文，修复回审为新的 subAgent；实现者切角色自审、继承实现对话或没有真实返回都不算独立 review。缺证据返回 DELIVERY_REVIEW_ISOLATION_REQUIRED，禁止借普通单元验收绕过隔离要求。

Knowledge Trace 的 CP3 映射缺失返回 `PLAN_TRACE_GAP`；CP4/CP5 继续核对 actual Change、Operation 与 Validation 引用。
