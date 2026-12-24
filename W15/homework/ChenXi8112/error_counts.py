"""W15 研讨课二任务 2：with open 流式统计 access.log 错误次数。"""

from pathlib import Path

BASE = Path(__file__).resolve().parent


if __name__ == "__main__":
    counts = {}
    with open(BASE / "access.log", encoding="utf-8") as f:
        lines = (line.strip() for line in f)
        errors = (line for line in lines if "ERROR" in line)
        for e in errors:
            key = e.split()[1]
            counts[key] = counts.get(key, 0) + 1
    print(counts)

    # 反例：with 结束后文件已关闭，再消费留下的生成器会报 ValueError
    with open(BASE / "access.log", encoding="utf-8") as f:
        errors = (line for line in f if "ERROR" in line)
    try:
        next(errors)
    except ValueError as exc:
        print("with 外消费报错:", type(exc).__name__ + ": " + str(exc))
