import math
from collections import Counter

def vertex_id(i, j, N):
    vertex_index = j*(N+1)+i
    return vertex_index
 

def build_vertices(a, b, alpha_deg, M, N):

    # Step 1: Validate parameters

    if a <= 0:
        raise ValueError("a must be positive")
    if b <= 0:
        raise ValueError("b must be positive")
    if not (0 < alpha_deg < 90):
        raise ValueError("alpha_deg must be between 0 and 90(exclusive)")
    if M < 1 or type(M) is not int:
        raise ValueError("M must be a positive integer")
    if N <= 0 or type(N) is not int:
        raise ValueError("N must be a positive integer")

    alpha_rad = math.radians(alpha_deg)

    vertices = []

    for j in range(M + 1):

        for i in range(N + 1):
            x = i*b + (j%2)*a*math.cos(alpha_rad)
            y = j*a*math.sin(alpha_rad)

            # Store vertex coordinates
            vertices.append([x, y])

    return vertices

def build_edges(M, N):
    if M < 1 or type(M) is not int:
        raise ValueError("M must be a positive integer")
    if N < 1 or type(N) is not int:
        raise ValueError("N must be a positive integer")

    edges = []

    for j in range(M + 1):

        for i in range(N):

            # Calculate the first vertex ID
            v1 = vertex_id(i, j, N)

            # Calculate the second vertex ID
            v2 = vertex_id(i + 1, j, N)

            edges.append([v1, v2])

    for i in range(N + 1):

        for j in range(M):

            v1 = vertex_id(i, j, N)

            v2 = vertex_id(i, j + 1, N)

            edges.append([v1, v2])


    return edges

def assign_mv(M,N, mirror = False):
    if M < 1 or type(M) is not int:
        raise ValueError("M must be a positive integer")
    if N < 1 or type(N) is not int:
        raise ValueError("N must be a positive integer")

    assignments = []

    for j in range(M + 1):
        for i in range(N):
            if j == 0 or j == M:
                assignments.append("B")
            elif (i + j) % 2 == 0:
                assignments.append("M")
            else:
                assignments.append("V")
                pass

    for i in range(N + 1):
        for j in range(M):
            if i == 0 or i == N:
                assignments.append("B")
            elif i % 2 == 1:
                 assignments.append("M")
            else:
                assignments.append("V")

    if mirror:
        for i in range(len(assignments)):
            if assignments[i] == "M":
                assignments[i] = "V"
            elif assignments[i] == "V":
                assignments[i] = "M"


    return assignments

def fold_angles(assignments):

    angles = []

    for assignment in assignments:

        if assignment == "M":
           angles.append(-180)


        elif assignment == "V":

            angles.append(180)

        elif assignment == "B":
            angles.append(0)
        else:
            raise ValueError(f"Unsupported assignment: {assignment}")
    return angles

def generate_miura(a, b, alpha_deg, M, N, mirror=False):

    vertices = build_vertices(a, b, alpha_deg, M, N)

    edges = build_edges(M, N)

    assignments = assign_mv(M, N, mirror)

    angles = fold_angles(assignments)

    fold = {
        "file_spec": 1.1,
        "file_creator": "Origami Auto Design Pipeline",
        "frame_classes": ["creasePattern"],
        "frame_attributes": ["2D"],
        "frame_unit": "mm",

        "vertices_coords": vertices,
        "edges_vertices": edges,
        "edges_assignment": assignments,
        "edges_foldAngle": angles
    }

    return fold
print(
    generate_miura(
        52.5 / math.sin(math.radians(60)),
        74.25,
        60,
        4,
        4,
        mirror=True
    )
)