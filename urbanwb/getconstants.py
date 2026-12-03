"""Backward-compatible runoff event analysis imports."""

import fire

from urbanwb.analysis.event_analysis import (
    making_marks as making_marks,
)
from urbanwb.analysis.event_analysis import (
    ranking as ranking,
)
from urbanwb.analysis.event_analysis import (
    removekey as removekey,
)
from urbanwb.analysis.return_period import (
    find_corresponding_T_for_array as find_corresponding_T_for_array,
)
from urbanwb.analysis.statistics import (
    Analyse as Analyse,
)
from urbanwb.analysis.statistics import (
    getconstants as getconstants,
)
from urbanwb.analysis.statistics import (
    getconstants_measures as getconstants_measures,
)

if __name__ == "__main__":
    fire.Fire(getconstants)
