"""W15 研讨课二任务 2 续：with open 流式统计 fox.txt 词频。"""

from pathlib import Path

BASE = Path(__file__).resolve().parent


if __name__ == "__main__":
    counts = {}
    with open(BASE / "fox.txt", encoding="utf-8") as f:
        words = (w for line in f for w in line.split())
        for w in words:
            counts[w] = counts.get(w, 0) + 1
    print(counts)
    print("the 出现次数:", counts["the"])

    # 中途 raise 时 with 仍会关闭文件
    try:
        with open(BASE / "fox.txt", encoding="utf-8") as f:
            raise RuntimeError("模拟中途异常")
    except RuntimeError:
        print("中途 raise 后文件已关闭:", f.closed)
