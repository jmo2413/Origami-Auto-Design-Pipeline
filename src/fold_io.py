import json
from collections import Counter

import numpy as np

def load_fold(path):
    with open(path, encoding="utf-8") as f:   # 打开文件，用完自动关闭
        return json.load(f)                   # 把 JSON 文本变成 Python 字典

def describe_fold(fold):
    n_v = len(fold["vertices_coords"])   # 提示：用 len()，数 "vertices_coords" 这个列表
    n_e = len(fold["edges_vertices"])   # 数 "edges_vertices"
    n_f = len(fold["faces_vertices"])   # 数 "faces_vertices"
    
    count = Counter(fold["edges_assignment"])

    return n_v, n_e, n_f, dict(count)

def calculate_crease_lengths(fold):
    vertices_coords = np.array(fold["vertices_coords"])
    edges_vertices = np.array(fold["edges_vertices"])
    
    crease_lengths = []
    for edge in edges_vertices:
        v1, v2 = edge
        length = float(np.linalg.norm(vertices_coords[v1] - vertices_coords[v2]))
        crease_lengths.append(length)

    return crease_lengths

def validate_structure(fold):
    problems = []
    
    vertices = fold["vertices_coords"]
    edges = fold["edges_vertices"]
    faces = fold["faces_vertices"]
    assignments = fold["edges_assignment"]
    fold_angles = fold["edges_foldAngle"]

    if len(edges) != len(assignments) or len(edges) != len(fold_angles):
        problems.append(
            ("length_mismatch", None, (len(edges), len(assignments), len(fold_angles)))
        )            
        return problems
    for edge_id, edge in enumerate(edges):
        for vertex_id in edge:
            if (
                    type(vertex_id) is not int
                    or vertex_id < 0
                    or vertex_id >= len(vertices)
                ):
                    problems.append(
                        ("index_out_of_range", edge_id, vertex_id)
                    )
                    return problems

    for face_id, face in enumerate(faces):
        for vertex_id in face:
            if (
                    type(vertex_id) is not int
                    or vertex_id < 0
                    or vertex_id >= len(vertices)
                ):
                    problems.append(
                        ("index_out_of_range", face_id, vertex_id)
                    )
                    return problems
    
    edge_lookup = {}
    edge_usage = [0] * len(edges)
    for edge_id, (a, b) in enumerate(edges):
        key = tuple(sorted((a, b)))
        edge_lookup[key] = edge_id
    for face_id, face in enumerate(faces):
        for i in range(len(face)):
            a = face[i]
            b = face[(i + 1) % len(face)]

            key = tuple(sorted((a, b)))

            if key not in edge_lookup:
                problems.append(
                    ("face_edge_missing", face_id, (a, b))
                )
            else:
                edge_id = edge_lookup[key]
                edge_usage[edge_id] += 1
    for edge_id, assignment in enumerate(assignments):

        if assignment == "B":
            expected = 1
        elif assignment in ("M", "V"):
            expected = 2
        else:
            continue

        actual = edge_usage[edge_id]

        if actual != expected:
            problems.append(
                ("edge_usage_mismatch", edge_id, (actual, expected))
            )
    for face_id, face in enumerate(faces):
        signed_area = 0
        for i in range(len(face)):

            a = face[i]
            b = face[(i + 1) % len(face)]

            x1, y1 = vertices[a]
            x2, y2 = vertices[b]
            signed_area += (x1*y2 - x2*y1)/2
        if signed_area < 0:
            problems.append(
                 ("face_area_negative", face_id, signed_area)
            )

    return problems
            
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

def save_fold(fold, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(fold, f, indent=2)

if __name__ == "__main__":
    fold = load_fold("tests/data/miura_fold_4x4.fold")
    print(describe_fold(fold))
    crease_lengths = calculate_crease_lengths(fold)
    rounded_lengths = [round(length, 2) for length in crease_lengths]
    length_counts = Counter(rounded_lengths)
    for length, count in length_counts.items():
        print(f"{length} mm: {count} edges")
    print(validate_structure(fold))


