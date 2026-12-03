"""Backward-compatible simulation entry points."""

import fire

from urbanwb.simulation.batch_runner import (
    run_measures as run_measures,
)
from urbanwb.simulation.batch_runner import (
    run_measures_exception as run_measures_exception,
)
from urbanwb.simulation.scenario_manager import run_all as run_all

if __name__ == "__main__":
    fire.Fire()
