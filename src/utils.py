"""工具函数模块 — 供 /explain 技能练习解读"""

import hashlib
import re
from functools import wraps
from time import time


def timer(func):
    """计时装饰器：测量函数执行时间"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time()
        result = func(*args, **kwargs)
        elapsed = time() - start
        print(f"[{func.__name__}] 耗时: {elapsed:.3f}s")
        return result
    return wrapper


def validate_email(email: str) -> bool:
    """验证邮箱格式"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def hash_password(password: str, salt: str = "default_salt") -> str:
    """密码哈希（简化版，仅供学习）"""
    return hashlib.sha256(f"{salt}:{password}".encode()).hexdigest()


def paginate(items: list, page: int = 1, per_page: int = 10) -> dict:
    """分页工具"""
    total = len(items)
    start = (page - 1) * per_page
    end = start + per_page
    return {
        "items": items[start:end],
        "page": page,
        "per_page": per_page,
        "total": total,
        "pages": (total + per_page - 1) // per_page,
    }


def flatten(nested: list) -> list:
    """展平嵌套列表"""
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


class RateLimiter:
    """简单的速率限制器"""

    def __init__(self, max_calls: int, period: float):
        self.max_calls = max_calls
        self.period = period
        self.calls: list[float] = []

    def allow(self) -> bool:
        now = time()
        self.calls = [t for t in self.calls if now - t < self.period]
        if len(self.calls) >= self.max_calls:
            return False
        self.calls.append(now)
        return True
