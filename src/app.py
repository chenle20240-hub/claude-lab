"""示例应用：一个简单的任务管理 API，供学习 Claude Code 特性时使用"""

import json
import os
import sqlite3
from pathlib import Path
from datetime import datetime


DB_PATH = Path(__file__).parent.parent / "data" / "tasks.db"


def get_db() -> sqlite3.Connection:
    """获取数据库连接"""
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            status TEXT DEFAULT 'pending',
            priority TEXT DEFAULT 'medium',
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            completed_at TEXT
        )
    """)
    conn.commit()
    return conn


def add_task(title: str, priority: str = "medium") -> dict:
    """添加新任务"""
    conn = get_db()
    cursor = conn.execute(
        "INSERT INTO tasks (title, priority) VALUES (?, ?)",
        (title, priority)
    )
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    return {"id": task_id, "title": title, "priority": priority, "status": "pending"}


def list_tasks(status: str = None) -> list[dict]:
    """列出任务"""
    conn = get_db()
    if status:
        rows = conn.execute("SELECT * FROM tasks WHERE status = ?", (status,)).fetchall()
    else:
        rows = conn.execute("SELECT * FROM tasks ORDER BY created_at DESC").fetchall()
    conn.close()
    return [dict(row) for row in rows]


def complete_task(task_id: int) -> bool:
    """完成任务"""
    conn = get_db()
    now = datetime.now().isoformat()
    cursor = conn.execute(
        "UPDATE tasks SET status = 'done', completed_at = ? WHERE id = ?",
        (now, task_id)
    )
    conn.commit()
    updated = cursor.rowcount > 0
    conn.close()
    return updated


def delete_task(task_id: int) -> bool:
    """删除任务"""
    conn = get_db()
    cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    return deleted


def get_stats() -> dict:
    """获取任务统计"""
    conn = get_db()
    total = conn.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    pending = conn.execute("SELECT COUNT(*) FROM tasks WHERE status = 'pending'").fetchone()[0]
    done = conn.execute("SELECT COUNT(*) FROM tasks WHERE status = 'done'").fetchone()[0]
    conn.close()
    return {"total": total, "pending": pending, "done": done}


# ─── 故意留一些问题供 code-reviewer 和 bug-fixer 练习 ───

def search_tasks(keyword):
    # BUG: SQL 注入漏洞（供 code-reviewer 发现）
    conn = get_db()
    rows = conn.execute(f"SELECT * FROM tasks WHERE title LIKE '%{keyword}%'").fetchall()
    conn.close()
    return [dict(row) for row in rows]


def export_tasks(filepath):
    # BUG: 没有路径验证（供 code-reviewer 发现）
    tasks = list_tasks()
    with open(filepath, "w") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)
    return True


# 硬编码的配置（供 code-reviewer 发现）
API_KEY = "sk-test-not-real-key-12345"
DEBUG_MODE = True


if __name__ == "__main__":
    # 简单测试
    print("添加任务:", add_task("学习 Claude Code Skill"))
    print("添加任务:", add_task("学习 Subagent", "high"))
    print("所有任务:", list_tasks())
    print("统计:", get_stats())
