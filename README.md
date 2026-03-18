# Claude Lab — Claude Code 特性学习实验室

学习 Claude Code 核心扩展特性的实验项目。

## 涵盖特性

| 特性 | 说明 | 位置 |
|------|------|------|
| **Skill** | 自定义斜杠命令 | `.claude/skills/` |
| **Subagent** | 自定义子代理 | `.claude/agents/` |
| **Hook** | 生命周期钩子 | `.claude/hooks/` + `settings.json` |
| **Rules** | 持久化规则 | `.claude/rules/` |

## 快速开始

```bash
# 克隆项目
git clone <repo-url>
cd claude-lab

# 配置 API
cp .env.example .env
# 编辑 .env 填入你的 API Key

# 运行示例代码
python3 src/app.py

# 运行测试
python3 tests/test_app.py
```

## 学习路线

1. **Skill 基础** — 试试 `/todo add 学习任务` 和 `/explain src/app.py`
2. **Subagent 基础** — 让 `code-reviewer` 审查 `src/app.py`（有故意留的 bug）
3. **Hook 自动化** — 观察危险命令拦截和文件保护
4. **Rules 规则** — 写代码时观察安全和风格规则生效
5. **多代理协作** — reviewer 发现问题 → bug-fixer 修复
6. **MCP Server** — 接入外部数据源（进阶）

## 示例代码中的故意问题

`src/app.py` 中留有以下问题供练习：
- SQL 注入漏洞 (`search_tasks`)
- 路径遍历风险 (`export_tasks`)
- 硬编码密钥 (`API_KEY`)
- 调试模式开启 (`DEBUG_MODE`)
