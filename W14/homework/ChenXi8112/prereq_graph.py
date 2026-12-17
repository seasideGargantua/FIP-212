"""W14 研讨课一任务 1：课程先修有向图建模（邻接表，存出边）。"""

# 箭头从“先修”指向“后续”
prereq = {
    "P": {"D", "DB"},
    "D": {"A", "OS"},
    "A": {"N"},
    "DB": set(),
    "OS": {"N"},
    "N": set(),
}

out_degree = {u: len(prereq[u]) for u in prereq}
in_degree = {u: 0 for u in prereq}
for u in prereq:
    for v in prereq[u]:
        in_degree[v] += 1
print("出度:", out_degree)      # P、D 并列最大，均为 2
print("入度:", in_degree)       # N 最大，为 2
