from src.miura_generator import generate_miura
from src.geometry import interior_vertices, incident_edges, angle_of, check_maekawa
def check_vertices(fold, tol=0.01):

    issues = []
    odd_vertices = set()
    interiors = interior_vertices(fold)
    edge_map = incident_edges(fold)
    for vertex in interiors:
        degree = len(edge_map[vertex])
        if degree % 2 != 0:
            issues.append(("odd_degree", vertex, degree))
            odd_vertices.add(vertex)
            continue
        angles = []
        for edge_id in edge_map[vertex]:
            a, b = fold["edges_vertices"][edge_id]
            other = b if a == vertex else a
            x1, y1 = fold["vertices_coords"][vertex]
            x2, y2 = fold["vertices_coords"][other]
            dx = x2 - x1
            dy = y2 - y1
            angle = angle_of(dx,dy)
            angles.append(angle)
        angles.sort()
        sectors = []
        for i in range(len(angles) -1):
            sectors.append(angles[i+1] - angles[i])
        sectors.append(angles[0] + 360 - angles[-1])
        odd_sum = sum(sectors[1::2])
        even_sum = sum(sectors[::2])
        if abs(even_sum - odd_sum) > tol:
            issues.append(("kawasaki", vertex, (even_sum, odd_sum)))
    for issue in check_maekawa(fold):

        issue_type = issue[0]
        vertex = issue[1]

        if issue_type == "odd_degree":
            continue

        if vertex in odd_vertices:
            continue

        issues.append(issue)
    return issues


fold = generate_miura(30, 40, 70, 2, 2)
print(check_vertices(fold))
