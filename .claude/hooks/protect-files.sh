#!/bin/bash
# PreToolUse Hook: 保护敏感文件不被修改
# 当 Edit/Write 工具触发时检查目标文件

INPUT=$(cat)
FILE_PATH=$(echo "$INPUT" | python3 -c "import sys,json; print(json.load(sys.stdin).get('tool_input',{}).get('file_path',''))" 2>/dev/null)

# 受保护的文件模式
PROTECTED=(
  ".env"
  ".env.local"
  ".git/"
  "node_modules/"
  "package-lock.json"
)

for pattern in "${PROTECTED[@]}"; do
  if echo "$FILE_PATH" | grep -qF "$pattern"; then
    echo "[Hook 拦截] 受保护文件不可修改: $FILE_PATH (匹配规则: $pattern)" >&2
    exit 2
  fi
done

exit 0
