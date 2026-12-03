"""Backward-compatible exports for the UrbanWB core API and command line."""

import fire

from urbanwb.core.io import (
    check_parameters,
    read_inputdata,
    read_parameters,
    read_parameters_csv,
    read_parameters_exception,
)
from urbanwb.core.model import UrbanwbModel
from urbanwb.core.output import batch_run_measure, batch_run_sdf, save_to_csv
from urbanwb.core.runner import running, timer
from urbanwb.analysis.balance_checker import water_balance_checker
from urbanwb.config.base_reader import read_parameter_base
from urbanwb.config.csv_reader import read_parameter_measure_csv
from urbanwb.config.measure_reader import read_parameter_measure
from urbanwb.closedpaved import ClosedPaved
from urbanwb.groundwater import Groundwater
from urbanwb.measure import Measure
from urbanwb.openpaved import OpenPaved
from urbanwb.openwater import OpenWater
from urbanwb.pavedroof import PavedRoof
from urbanwb.sewersystem import SewerSystem
from urbanwb.unpaved import Unpaved
from urbanwb.unsaturatedzone import UnsaturatedZone
from urbanwb.utils.calculators import gwlcalc
from urbanwb.utils.logger import setuplog
from urbanwb.utils.selectors import soil_selector
from urbanwb.utils.sdf import SDF_curve2, get_segment_index

if __name__ == "__main__":
    fire.Fire()
