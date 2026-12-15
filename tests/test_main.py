import logging
from pathlib import Path

import pandas as pd
import pytest

from urbanwb.main import batch_run_sdf


@pytest.fixture
def sdf_inputs(tmp_path, monkeypatch):
    inputs = Path(__file__).resolve().parents[1] / "examples" / "input"
    forcing = tmp_path / "forcing.csv"
    pd.read_csv(inputs / "ep_ts.csv", nrows=48).to_csv(forcing, index=False)
    monkeypatch.setattr(
        "urbanwb.main.setuplog", lambda *args, **kwargs: logging.getLogger(__name__)
    )
    return forcing, inputs / "ep_neighbourhood.ini", inputs / "ep_measure.ini"


@pytest.mark.parametrize(
    ("q_list", "progression", "baseline", "expected"),
    [
        ([4, 6, 4], True, 3, [3, 4, 4.5, 5, 5.5, 6]),
        ([4, 8, 3], True, 3, [3, 4, 16 / 3, 20 / 3, 8]),
        ([5, 7, 8], True, 6, [5, 5.25, 5.5, 5.75, 6, 6.25, 6.5, 6.75, 7]),
        ([6, 4, 5], False, 3, [3, 4, 5, 6]),
    ],
)
def test_batch_run_sdf_capacities(
    tmp_path, sdf_inputs, q_list, progression, baseline, expected
):
    output = tmp_path / "sdf.csv"
    batch_run_sdf(
        *sdf_inputs,
        str(output),
        q_list=q_list,
        baseline_q=baseline,
        arithmetic_progression=progression,
    )

    results = pd.read_csv(output, index_col=0)
    assert results.columns[0] == f"baseline_{float(baseline)}"
    assert results.columns[1:].astype(float).tolist() == pytest.approx(expected)


@pytest.mark.parametrize(
    ("q_list", "message"),
    [
        ([4, 6], "min, max, steps"),
        ([6, 4, 2], "min must be less than max"),
        ([4, 6, 0], "positive integer"),
        ([4, 6, 2.5], "positive integer"),
    ],
)
def test_batch_run_sdf_invalid_progression(tmp_path, sdf_inputs, q_list, message):
    with pytest.raises(SystemExit, match=message):
        batch_run_sdf(
            *sdf_inputs, str(tmp_path / "sdf.csv"), q_list, arithmetic_progression=True
        )
