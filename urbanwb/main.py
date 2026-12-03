"""Backward-compatible exports for the UrbanWB core API and command line."""

import fire

from urbanwb.analysis.balance_checker import (
    water_balance_checker as water_balance_checker,
)
from urbanwb.closedpaved import ClosedPaved as ClosedPaved
from urbanwb.config.base_reader import read_parameter_base as read_parameter_base
from urbanwb.config.csv_reader import (
    read_parameter_measure_csv as read_parameter_measure_csv,
)
from urbanwb.config.measure_reader import (
    read_parameter_measure as read_parameter_measure,
)
from urbanwb.core.io import (
    check_parameters as check_parameters,
)
from urbanwb.core.io import (
    read_inputdata as read_inputdata,
)
from urbanwb.core.io import (
    read_parameters as read_parameters,
)
from urbanwb.core.io import (
    read_parameters_csv as read_parameters_csv,
)
from urbanwb.core.io import (
    read_parameters_exception as read_parameters_exception,
)
from urbanwb.core.model import UrbanwbModel as UrbanwbModel
from urbanwb.core.output import (
    batch_run_measure as batch_run_measure,
)
from urbanwb.core.output import (
    batch_run_sdf as batch_run_sdf,
)
from urbanwb.core.output import (
    save_to_csv as save_to_csv,
)
from urbanwb.core.runner import (
    running as running,
)
from urbanwb.core.runner import (
    timer as timer,
)
from urbanwb.groundwater import Groundwater as Groundwater
from urbanwb.measure import Measure as Measure
from urbanwb.openpaved import OpenPaved as OpenPaved
from urbanwb.openwater import OpenWater as OpenWater
from urbanwb.pavedroof import PavedRoof as PavedRoof
from urbanwb.sewersystem import SewerSystem as SewerSystem
from urbanwb.unpaved import Unpaved as Unpaved
from urbanwb.unsaturatedzone import UnsaturatedZone as UnsaturatedZone
from urbanwb.utils.calculators import gwlcalc as gwlcalc
from urbanwb.utils.logger import setuplog as setuplog
from urbanwb.utils.sdf import (
    SDF_curve2 as SDF_curve2,
)
from urbanwb.utils.sdf import (
    get_segment_index as get_segment_index,
)
from urbanwb.utils.selectors import soil_selector as soil_selector

if __name__ == "__main__":
    fire.Fire()
