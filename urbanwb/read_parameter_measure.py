"""Backward-compatible measure parameter reader imports."""

from urbanwb.config.csv_reader import (
    read_parameter_measure_csv as read_parameter_measure_csv,
)
from urbanwb.config.measure_reader import read_parameter_measure

if __name__ == "__main__":
    print(read_parameter_measure("static_form_measure_for_measure.ini"))
    # fire.Fire(read_parameter_measure)
