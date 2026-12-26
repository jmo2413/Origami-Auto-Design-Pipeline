import math
import pytest
from src.miura_generator import generate_miura
from src.fold_io import load_fold

def test_miura_matches_a4():

    a4 = load_fold("tests/data/miura_fold_4x4.fold")

    generated = generate_miura(
        a=52.5 / math.sin(math.radians(60)),
        b=74.25,
        alpha_deg=60,
        M=4,
        N=4,
        mirror=True
    )
    assert generated["edges_vertices"] == a4["edges_vertices"]

    assert generated["faces_vertices"] == a4["faces_vertices"]

    assert generated["edges_assignment"] == a4["edges_assignment"]

    assert generated["edges_foldAngle"] == a4["edges_foldAngle"]

    # The 9 interior vertices
    interior_ids = [6, 7, 8, 11, 12, 13, 16, 17, 18]

    for vertex_id in interior_ids:

        generated_coord = generated["vertices_coords"][vertex_id]
        a4_coord = a4["vertices_coords"][vertex_id]

        assert generated_coord[0] == pytest.approx(
            a4_coord[0], abs=0.001
        )

        assert generated_coord[1] == pytest.approx(
            a4_coord[1], abs=0.001
        )
