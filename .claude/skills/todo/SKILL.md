---
name: todo
description: 管理项目待办事项。添加、查看、完成任务。
argument-hint: "[add|list|done] [内容]"
user-invocable: true
allowed-tools: Read, Write, Bash
---

# 任务管理

根据用户指令管理 `TODO.md` 文件中的待办事项。

## 指令说明

- `/todo add 任务内容` — 添加新任务
- `/todo list` — 列出所有任务
- `/todo done 任务编号` — 标记任务完成

用户输入: $ARGUMENTS

## 操作规则

1. 任务文件位于项目根目录的 `TODO.md`
2. 如果文件不存在，自动创建
3. 格式：
   - 未完成: `- [ ] 任务内容`
   - 已完成: `- [x] 任务内容`
4. 每个任务前标注编号，从 1 开始
5. 添加任务时自动追加到末尾
6. 操作完成后显示当前任务列表摘要
