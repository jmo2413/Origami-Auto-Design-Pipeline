from copy import deepcopy

from src.miura_generator import generate_miura
from src.check_vertices import check_vertices
from src.fold_io import load_fold

import pytest

@pytest.mark.parametrize("dx, dy", [
    (0, 1),
    (1, 1),
])
def test_move_vertex_6_xy(dx, dy):

    fold = generate_miura(30, 40, 70, 4, 4)
    damaged = deepcopy(fold)

    damaged["vertices_coords"][6][0] += dx
    damaged["vertices_coords"][6][1] += dy

    issues = check_vertices(damaged)

    kawasaki_vertices = sorted(
        issue[1]
        for issue in issues
        if issue[0] == "kawasaki"
    )

    assert kawasaki_vertices == [6, 7, 11]


def test_a4_tolerance():

    a4 = load_fold("tests/data/miura_fold_4x4.fold")

    assert check_vertices(a4, tol=1e-6) == []
    assert check_vertices(a4, tol=0.01) == []


def test_move_vertex_6_x():

    # Generate a valid 4×4 Miura
    fold = generate_miura(30, 40, 70, 4, 4)

    # Make an independent copy
    damaged = deepcopy(fold)

    # Move vertex 6 by +1 mm along x
    damaged["vertices_coords"][6][0] += 1

    # Run vertex validation
    issues = check_vertices(damaged)
    print("All issues:", issues)
    kawasaki_vertices = [
    issue[1]
    for issue in issues
    if issue[0] == "kawasaki"
    ]

    assert kawasaki_vertices == [11]
    

def test_remove_edge():

    fold = generate_miura(30, 40, 70, 4, 4)

    damaged = deepcopy(fold)

    # Find edge [6, 7]
    edge_index = damaged["edges_vertices"].index([6, 7])

    # Remove the edge and its corresponding data
    damaged["edges_vertices"].pop(edge_index)
    damaged["edges_assignment"].pop(edge_index)
    damaged["edges_foldAngle"].pop(edge_index)

    issues = check_vertices(damaged)

    odd_vertices = [
        issue[1]
        for issue in issues
        if issue[0] == "odd_degree"
    ]

    assert sorted(odd_vertices) == [6, 7]

def test_boundary_vertices_skipped():

    fold = generate_miura(30, 40, 70, 4, 4)

    damaged = deepcopy(fold)

    # Move boundary vertex 0
    damaged["vertices_coords"][0][0] += 10

    issues = check_vertices(damaged)

    reported_vertices = [issue[1] for issue in issues]

    assert 0 not in reported_vertices
