# Cursor / Grok Harness

按 hooks/hooks-cursor.json 注册 sessionStart，仅注入入口位置和适用范围。已注册旧 preToolUse 的用户可移除该项，原脚本保留兼容，不再修改 Read 参数。分段读取遇到截断时继续取所需章节。
