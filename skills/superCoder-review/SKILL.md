---
name: superCoder-review
description: superCoder 专用，由主入口路由或点名时用于显式审查或正式单元送审。
---

# superCoder 复核（Review）

仅处理显式 superCoder 审查或执行者送审。独立请求只读返回一次。已被派发的 Reviewer 直接审查并返回，不再派发、修复、核账或启动验收。普通独立 code review 交宿主。

## 执行产物位置

创建、读取或恢复账本前，读取 `../superCoder/references/shared/artifact-root.md` 并解析产物根目录；本技能所有 `.coder` 路径均按该规则替换。

## 按当前动作读取

只取适用章节，已核过的相同版本直接复用。引用其他协议不触发其工作流。

- `references/review.md`
- 所有 review 与修复回审先读取 `references/vibe-coding-review.md` 的独立 subAgent 规则；新上下文只收必要原始输入，不继承实现对话，审查 subAgent 不参与修复
- 需求实现候选完成、目标整体验收或修复回审时读取 `references/vibe-coding-review.md`；STANDARD / CONTROLLED 生成正式报告读取 `../superCoder/assets/templates/delivery-review.md`，LIGHT 保留内联报告
- 交付链内的自动 review 读取 `../superCoder/references/shared/advancement-mode.md`
- 需要批准、条件批准、阻断或与其他协议组合时读取 `../superCoder/references/shared/decision-contract.md`
- 请求 CP review 或正式产物判断时读取 `../superCoder-checkpoint/references/checkpoint.md`
- review 涉及完成、提交范围或交付批准时读取 `../superCoder-ledger-audit/references/ledger-audit.md`
- 涉及文档和 MR checklist 覆盖时读取 `../superCoder-checkpoint/references/document-review-checklist.md`

## 职责

- 确认用户明确选择了 superCoder review，或当前已处于 superCoder 交付链的内部 review Gate。
- 在判断前定义 review 范围和证据来源。
- 从目标、约束和不变量重新推导最小方案，对当前方案做对抗性审查；按 `references/review.md` 验证核心机制的消融证据、复杂度必要性和模块边界。
- 按严重程度报告 findings；review 代码时提供文件和行号引用。
- 区分代码正确性、回归风险、流程合规性和发布 readiness。
- 返回明确的批准、条件批准或阻断决策。
- 将 findings 映射到统一 `decision`，但不重复实现账本审计或 Checkpoint 规则。
- 执行者在验证通过后统一送审，最后单元合并需求累计范围。自动初审一次，最多一次差异回审，未解决则停止自动循环并保留阻断。
- 每轮实际派发新的隔离审查 subAgent，保留真实身份/派发/原始返回；不可派发时不使用主 Agent 自审代替，不伪造独立审查或 PASS。

## 禁止事项

- 在应由 harness 原生 code review 技能处理时抢占普通 review 请求。
- 为普通独立 “review current changes” 请求生成 `.coder` review 产物。
- 在缺少账本和验证证据时批准发布或提交范围。
- 将推测性担忧与已确认 findings 混在一起。
