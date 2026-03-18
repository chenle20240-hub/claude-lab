# Claude Lab — Claude Code 特性学习实验室

## 项目目标

通过实战学习 Claude Code 的核心扩展特性：Skill、Subagent、Hook、Rules、MCP Server。

## 项目结构

```
.claude/agents/      → 自定义子代理 (code-reviewer, doc-writer, bug-fixer)
.claude/skills/      → 自定义技能 (/todo, /explain, /db-query)
.claude/hooks/       → 钩子脚本 (命令拦截、文件保护、完成通知)
.claude/rules/       → 规则文件 (安全规则、风格规则)
src/                 → 示例代码
data/                → 示例数据
tests/               → 测试代码
```

## 自定义 Skill（斜杠命令）

- `/todo add|list|done` — 任务管理
- `/explain 文件路径` — 代码解读

## 自定义 Agent（子代理）

- `code-reviewer` — 代码审查，写完代码后自动触发
- `doc-writer` — 文档生成
- `bug-fixer` — Bug 分析与修复

## Hook（钩子）

- `validate-bash.sh` — 拦截危险 Bash 命令
- `protect-files.sh` — 保护 .env 等敏感文件
- `notify-done.sh` — 任务完成时桌面通知

## API 配置

使用阿里百炼 DashScope API，配置在 .env 文件中。

## 常用操作

- 审查代码: 提及 `code-reviewer` 或写完代码后自动触发
- 生成文档: 提及 `doc-writer`
- 修复 Bug: 提及 `bug-fixer`
