"""Backward-compatible runoff event analysis imports."""

import fire

from urbanwb.analysis.event_analysis import making_marks, ranking, removekey
from urbanwb.analysis.return_period import find_corresponding_T_for_array
from urbanwb.analysis.statistics import Analyse, getconstants, getconstants_measures

if __name__ == "__main__":
    fire.Fire(getconstants)
