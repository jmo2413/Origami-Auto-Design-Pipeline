import pytest
from src.miura_generator import build_vertices

def test_vertex_count():
    vertices = build_vertices(30, 40, 70, 4, 4)
    assert len(vertices) == 25

def test_rectangular_grid():
    M = 2
    N = 3

    vertices = build_vertices(30, 40, 70, M, N)

    # Check total number of vertices
    assert len(vertices) == 12

    # Check vertex coordinates
    assert vertices[5] == pytest.approx(
        [50.2606, 28.1908],
        abs=1e-4
    )

    # Check the last vertex
    assert vertices[11] == pytest.approx(
        [120, 56.3816],
        abs=1e-4
    )