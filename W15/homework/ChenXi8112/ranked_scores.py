"""W15 研讨课二任务 3A：名次不改原表。"""


if __name__ == "__main__":
    scores = [88, 72, 95, 72, 60]
    ranks = sorted(scores, reverse=True)
    print(ranks)
    print(scores)
