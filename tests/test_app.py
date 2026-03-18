"""任务管理 API 测试"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from app import add_task, list_tasks, complete_task, delete_task, get_stats


def test_add_and_list():
    task = add_task("测试任务")
    assert task["title"] == "测试任务"
    assert task["status"] == "pending"

    tasks = list_tasks()
    assert len(tasks) > 0


def test_complete():
    task = add_task("待完成任务")
    assert complete_task(task["id"])

    tasks = list_tasks("done")
    ids = [t["id"] for t in tasks]
    assert task["id"] in ids


def test_stats():
    stats = get_stats()
    assert "total" in stats
    assert "pending" in stats
    assert "done" in stats


if __name__ == "__main__":
    test_add_and_list()
    print("test_add_and_list PASSED")
    test_complete()
    print("test_complete PASSED")
    test_stats()
    print("test_stats PASSED")
    print("All tests passed!")
