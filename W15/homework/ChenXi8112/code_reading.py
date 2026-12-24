"""W15 研讨课二任务 3D：排序代码阅读与修正。"""

if __name__ == "__main__":
    scores = [88, 72, 95, 72, 60]
    # 原错误写法 ranks = scores.sort(reverse=True)：ranks 得 None，scores 被原地修改
    ranks = sorted(scores, reverse=True)
    print(ranks)
    print(scores)
