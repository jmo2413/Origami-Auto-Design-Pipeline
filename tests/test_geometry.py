import pytest
from pathlib import Path
from collections import Counter
from src.fold_io import load_fold
from src.geometry import angle_of, incident_edges, interior_vertices, estimate_params
DATA = Path(__file__).parent / "data"
from src.geometry import angle_of

def test_zero_vector():
    with pytest.raises(ValueError):
        angle_of(1, -1e-20)
def test_approx():
    assert angle_of(-30.31,52.5) == pytest.approx(120, abs=1e-2)
def test_params():
    fold = load_fold("tests/data/miura_fold_4x4.fold")
    params = estimate_params(fold)

    assert params["n_cols"] == 4
    assert params["n_rows"] == 4
    assert params["alpha_deg"] == pytest.approx(60, abs=0.01)