
import json
import math
def load_fold(path):
    with open(path, encoding="utf-8") as f:   # 打开文件，用完自动关闭
        return json.load(f)                   # 把 JSON 文本变成 Python 字典

def angle_of(dx, dy):
    if dx == 0 and dy == 0:
        raise ValueError("Zero vector has no defined angle")

    radians = math.atan2(dy, dx)
    degree = math.degrees(radians)
    positive_degree = degree % 360
    if not( 0 <= positive_degree < 360):
        raise ValueError(f"Angle {positive_degree} is out of range [0, 360)")

    return positive_degree

def incident_edges(fold):
    edges = fold["edges_vertices"]
    n_vertices = len(fold["vertices_coords"])

    incident = {i: [] for i in range(n_vertices)}

    for edge_id, (v1, v2) in enumerate(edges):
        incident[v1].append(edge_id)
        incident[v2].append(edge_id)

    return incident

def interior_vertices(fold):
    incident = incident_edges(fold)
    assignments = fold["edges_assignment"]

    interior = []

    for vertex_id, edge_ids in incident.items():
        is_boundary = any(
            assignments[edge_id] == "B"
            for edge_id in edge_ids
        )

        if not is_boundary:
            interior.append(vertex_id)

    return interior

def mv_counts(fold):
    incident = incident_edges(fold)
    interior = interior_vertices(fold)
    assignments = fold["edges_assignment"]

    counts = {}

    for vertex_id in interior:

        mountain = 0
        valley = 0

        for edge_id in incident[vertex_id]:
            if assignments[edge_id] == "M":
                mountain += 1
            elif assignments[edge_id] == "V":
                valley += 1
        counts[vertex_id] = (mountain, valley)

    return counts

def check_maekawa(fold):
    counts = mv_counts(fold)

    problems = []

    for vertex_id, (mountain, valley) in counts.items():
        if (mountain - valley) not in (-2, 2):
            problems.append(
                ("maekawa", vertex_id, (mountain, valley))
            )
        if (mountain + valley) % 2 != 0:
            problems.append(
                ("odd_degree", vertex_id, (mountain, valley))
            )

    return problems

def estimate_params(fold):
    vertices = fold["vertices_coords"]
    x1, y1 = vertices[0]
    x2,y2 = vertices[1]
    n_col = 0
    for i in range(len(vertices)):
        x, y = vertices[i]
    
        if round(y, 2) == round(vertices[0][1], 2):
            n_col += 1
    
    n_col -= 1
    
    y_values = []
    
    for i in range(len(vertices)):
        x, y = vertices[i]
        y_values.append(round(y, 2))       
    unique_y = set(y_values)  
    n_row = len(unique_y) - 1

    if (n_col + 1) * (n_row + 1) != len(vertices):
        raise ValueError("Input is not a valid grid")

    x3,y3 = vertices[5]
    x4,y4 = vertices[6]
    b = x2 - x1
    h = y3 - y1
    s = x4 - x2
    a = round(math.sqrt((s)**2 + (h)**2),2)
    alpha = round(angle_of(s, h),2)
    paper_length = round(n_col * b, 2)
    paper_width = round(n_row * h, 2)
    
    return {
        "a": a,
        "b": b,
        "alpha_deg": alpha,
        "n_rows": n_row,
        "n_cols": n_col,
        "paper_length": paper_length,
        "paper_width": paper_width
    }

if __name__ == "__main__":
    fold = load_fold("tests/data/miura_fold_4x4.fold")
    params = estimate_params(fold)
    print(params)