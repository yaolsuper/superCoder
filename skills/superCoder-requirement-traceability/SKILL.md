---
name: superCoder-requirement-traceability
description: superCoder 专用，由主入口路由或点名时用于需求关联与落地摘要。
---

# superCoder 需求追踪

本子技能负责 superCoder 交付链中的需求级最终落地摘要和跨需求关联发现，不负责产品代码实现、MR 验收、替代 analysis / plan / execution 账本，也不独立抢占产品需求或 spec 优化请求。

## 执行产物位置

创建、读取或恢复账本前，读取 `../superCoder/references/shared/artifact-root.md` 并解析产物根目录；本技能所有 `.coder` 路径均按该规则替换。

## 按当前动作读取

只取适用章节，已核过的相同版本直接复用。引用其他协议不触发其工作流。

- `references/requirement-traceability.md`
- 生成摘要时读取 `../superCoder/assets/templates/requirement-delivery-summary.md`
- 需求完成判断需要 `../superCoder-ledger-audit/references/ledger-audit.md`
- 最终放行需要 `../superCoder-checkpoint/references/checkpoint.md`

## 职责

- STANDARD / CONTROLLED 于需求整体完成前生成最终落地摘要；LIGHT 在 light-task.md 中记录最终业务结果。Knowledge Trace 仅控制知识卡与关联图，历史关联按任务需要有界检索。
- 从最终验收事实中提炼 Why / Who / What，注明影响用户的未解决失败和验证局限。历史复现按 `../superCoder/references/shared/design-history.md` 查原始验证，不只看摘要。
- 维护可检索的 `relation_keys` 和历史需求关系。
- 在开发分析，或显式指定由 superCoder 执行的新需求分析中，有界发现候选历史需求并输出证据化关系判断。

## 禁止事项

- 在单个 MR 完成但需求尚未结束时提前生成最终摘要。
- 从计划中的预计实现直接复制成最终实现。
- 仅凭宽泛关键词确认需求关联。
- 用最终摘要替代 analysis、plan、MR、执行记录、验证记录或 CP5。
- 在最终摘要中写入文件、类、方法、命令、diff、Checkpoint 或产物索引等实施细节。
## CLI-first 资源

启用 Knowledge Trace 时，先读取 `references/knowledge-index.md`，并通过 `skills/superCoder/scripts/coder_knowledge.py` 做有界发现、查询和 completion materialization；不得直接把 `_index` 当事实源。
