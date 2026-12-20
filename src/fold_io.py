import json
from collections import Counter


def load_fold(path):
    with open(path, encoding="utf-8") as f:   # 打开文件，用完自动关闭
        return json.load(f)                   # 把 JSON 文本变成 Python 字典

def describe_fold(fold):
    n_v = len(fold["vertices_coords"])   # 提示：用 len()，数 "vertices_coords" 这个列表
    n_e = len(fold["edges_vertices"])   # 数 "edges_vertices"
    n_f = len(fold["faces_vertices"])   # 数 "faces_vertices"
    
    count = Counter(fold["edges_assignment"])

    return n_v, n_e, n_f, dict(count)

if __name__ == "__main__":
    print(describe_fold(load_fold("tests/data/miura_fold_4x4.fold")))
   