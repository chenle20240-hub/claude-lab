#!/bin/bash
# Stop Hook: Claude 完成响应时发送桌面通知 (macOS)

osascript -e 'display notification "Claude 已完成任务" with title "Claude Lab" sound name "Glass"' 2>/dev/null
exit 0
