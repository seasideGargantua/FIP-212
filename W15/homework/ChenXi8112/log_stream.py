"""W15 研讨课一任务 2b：io.StringIO 流式日志错误统计。"""

import io


if __name__ == "__main__":
    log = io.StringIO("""INFO user-login
ERROR db-timeout
INFO page-view
ERROR auth-failed
INFO user-logout
ERROR db-timeout
ERROR db-timeout
INFO page-view
ERROR auth-failed
""")
    lines = (line.strip() for line in log)
    errors = (line for line in lines if "ERROR" in line)
    counts = {}
    for e in errors:
        key = e.split()[1]
        counts[key] = counts.get(key, 0) + 1
    print(counts)
