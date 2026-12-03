from importlib import import_module

import pytest


@pytest.mark.parametrize(
    ("legacy_module", "implementation_module", "names"),
    [
        (
            "main",
            "core.io",
            (
                "read_parameters",
                "read_parameters_csv",
                "read_parameters_exception",
                "read_inputdata",
                "check_parameters",
            ),
        ),
        ("main", "core.runner", ("running", "timer")),
        ("main", "core.model", ("UrbanwbModel",)),
        ("main", "core.output", ("save_to_csv", "batch_run_measure", "batch_run_sdf")),
        (
            "getconstants",
            "analysis.statistics",
            ("Analyse", "getconstants", "getconstants_measures"),
        ),
        (
            "getconstants",
            "analysis.event_analysis",
            ("making_marks", "ranking", "removekey"),
        ),
        ("getconstants", "analysis.return_period", ("find_corresponding_T_for_array",)),
        ("gwlcalculator", "utils.calculators", ("gwlcalc",)),
        (
            "read_parameter_measure",
            "config.csv_reader",
            ("read_parameter_measure_csv",),
        ),
        ("run", "simulation.batch_runner", ("run_measures", "run_measures_exception")),
        ("run", "simulation.scenario_manager", ("run_all",)),
        (
            "sdf_curve",
            "utils.sdf",
            (
                "SDF_Curve",
                "SDF_curve2",
                "get_segment_index",
                "plot_sdf_curve",
                "running_counter",
            ),
        ),
        ("selector", "utils.selectors", ("et_selector", "soil_selector")),
        ("setlogger", "utils.logger", ("setuplog",)),
        (
            "waterbalance_checker",
            "analysis.balance_checker",
            ("water_balance_checker",),
        ),
    ],
)
def test_legacy_reexports_survive_lint_fixes(
    legacy_module, implementation_module, names
):
    legacy = import_module(f"urbanwb.{legacy_module}")
    implementation = import_module(f"urbanwb.{implementation_module}")

    for name in names:
        assert getattr(legacy, name) is getattr(implementation, name)
