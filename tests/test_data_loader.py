import pandas as pd

from src.data_loader import normalise_name


def test_normalise_collapses_spaces_and_case():
    raw = pd.Series(["Hub Watch Aug 15  Sales campaign "])
    assert normalise_name(raw).iloc[0] == "hub watch aug 15 sales campaign"


def test_normalise_handles_non_string_values():
    raw = pd.Series([None, 123], dtype=object)
    assert list(normalise_name(raw)) == ["unknown", "123"]
