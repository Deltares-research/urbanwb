from pathlib import Path

import pandas as pd
import pytest

from urbanwb.io import read_parameters
from urbanwb.pavedroof import PavedRoof
from urbanwb.runner import running


def test_running_preserves_component_index_error(monkeypatch):
    input_dir = Path(__file__).resolve().parents[1] / "examples" / "input"
    parameters = read_parameters(
        input_dir / "ep_neighbourhood.ini", input_dir / "ep_measure.ini"
    )
    forcing = pd.read_csv(input_dir / "ep_ts.csv", nrows=2)

    def fail_roof_step(self, **kwargs):
        raise IndexError("roof step failed")

    monkeypatch.setattr(PavedRoof, "sol", fail_roof_step)

    with pytest.raises(IndexError, match="roof step failed"):
        running(forcing, parameters)
