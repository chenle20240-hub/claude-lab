#!/bin/bash
# PreToolUse Hook: 拦截危险的 Bash 命令
# exit 0 = 放行, exit 2 = 拦截

INPUT=$(cat)
COMMAND=$(echo "$INPUT" | python3 -c "import sys,json; print(json.load(sys.stdin).get('tool_input',{}).get('command',''))" 2>/dev/null)

# 拦截危险命令
DANGEROUS_PATTERNS=(
  "rm -rf /"
  "rm -rf ~"
  "mkfs"
  "dd if="
  ":(){:|:;}"
  "chmod -R 777 /"
  ">(){ >|>&2;};>"
)

for pattern in "${DANGEROUS_PATTERNS[@]}"; do
  if echo "$COMMAND" | grep -qF "$pattern"; then
    echo "[Hook 拦截] 危险命令被阻止: $COMMAND" >&2
    exit 2
  fi
done

# 记录命令到日志
LOG_DIR="$(echo "$INPUT" | python3 -c "import sys,json; print(json.load(sys.stdin).get('cwd','.'))" 2>/dev/null)"
echo "[$(date '+%H:%M:%S')] BASH: $COMMAND" >> "$LOG_DIR/.claude/hooks/audit.log" 2>/dev/null

exit 0
