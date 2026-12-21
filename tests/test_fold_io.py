import json
import pytest
from src.fold_io import load_fold, describe_fold, calculate_crease_lengths, validate_structure
from pathlib import Path
from collections import Counter
DATA = Path(__file__).parent / "data"

def test_miura_counts():
    fold = load_fold("tests/data/miura_fold_4x4.fold")
    assert describe_fold(fold) == (25, 40, 16, {'B': 16, 'M': 10, 'V': 14})

def test_dict_len():
    fold = load_fold("tests/data/miura_fold_4x4.fold")
    assert len(fold["edges_vertices"]) == len(fold["edges_assignment"]) == len(fold["edges_foldAngle"])

def test_crease_lengths():
    fold = load_fold("tests/data/miura_fold_4x4.fold")
    crease_lengths = calculate_crease_lengths(fold)
    rounded_lengths = [round(length, 2) for length in crease_lengths]
    length_counts = Counter(rounded_lengths)
    assert length_counts == {74.25:16,104.56:2,43.94:2,52.5:8,60.62:12}

def test_valid_miura():
    fold = load_fold("tests/data/miura_fold_4x4.fold")

    assert validate_structure(fold) == []