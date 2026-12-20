import json
import pytest
from src.fold_io import load_fold, describe_fold
from pathlib import Path
DATA = Path(__file__).parent / "data"

def test_miura_counts():
    fold = load_fold("tests/data/miura_fold_4x4.fold")
    assert describe_fold(fold) == (25, 40, 16, {'B': 16, 'M': 10, 'V': 14})


def test_dict_len():
    fold = load_fold("tests/data/miura_fold_4x4.fold")
    assert len(fold["edges_vertices"]) == len(fold["edges_assignment"]) == len(fold["edges_foldAngle"])

def test_raw_file_is_invalid_json():
    with pytest.raises(json.JSONDecodeError):    
        load_fold("tests/data/miura_fold_raw 26-12-18.fold")