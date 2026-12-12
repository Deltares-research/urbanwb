import numpy as np
import pandas as pd
import toml

from urbanwb.read_parameter_base import read_parameter_base
from urbanwb.read_parameter_measure import (
    read_parameter_measure,
    read_parameter_measure_csv,
)


def read_inputdata(dyn_inp):
    """Reads input data (time series of precipitation and evaporation) from dynamic input file.

    Args:
        dyn_inp (string): the path of the input time series of precipitation and evaporation

    Returns:
        (dataframe): A dataframe of the time series of precipitation and evaporation

    """
    # The actual user-defined datetime format can be problematic.
    # Therefore, date is not parsed as datetime here.
    # rv = pd.read_csv(str(path) + "\\" + dyn_inp, parse_dates=["date"], dayfirst=True)
    rv = pd.read_csv(dyn_inp)

    # check if there is missing value in the input time series.
    num_nan = rv.isna().sum().sum()
    if num_nan != 0:
        raise SystemExit(
            f"There are {num_nan} missing values in time series. Please recheck input time series file."
        )
    return rv


def read_parameters(stat1_inp, stat2_inp):
    """Reads parameters for model initialization by calling "read_parameter_base" to read parameters from neighbourhood
    configuration file, calling "read_parameter_measure" to read parameters from measure configuration file, and
    computing area of xx without measure with given parameters.

    Args:
        stat1_inp (string): filename of neighbourhood configuration file
        stat2_inp (string): filename of measure configuration file

    Returns:
        (dictionary): A dictionary of all necessary parameters to initialize a model

    """
    parameter_base = read_parameter_base(stat1_inp)
    parameter_measure = read_parameter_measure(stat2_inp)
    d = {
        "pr_no_meas_area": parameter_base["tot_pr_area"]
        - parameter_measure["pr_meas_area"],
        "cp_no_meas_area": parameter_base["tot_cp_area"]
        - parameter_measure["cp_meas_area"],
        "op_no_meas_area": parameter_base["tot_op_area"]
        - parameter_measure["op_meas_area"],
        "up_no_meas_area": parameter_base["tot_up_area"]
        - parameter_measure["up_meas_area"],
        "uz_no_meas_area": parameter_base["tot_uz_area"]
        - parameter_measure["uz_meas_area"],
        "gw_no_meas_area": parameter_base["tot_gw_area"]
        - parameter_measure["gw_meas_area"],
        "swds_no_meas_area": parameter_base["tot_swds_area"]
        - parameter_measure["swds_meas_area"],
        "mss_no_meas_area": parameter_base["tot_mss_area"]
        - parameter_measure["mss_meas_area"],
        "ow_no_meas_area": parameter_base["tot_ow_area"]
        - parameter_measure["ow_meas_area"],
    }
    rv = {**parameter_base, **parameter_measure, **d}
    return rv


def read_parameters_csv(
    stat1_inp,
    measures_path,
    neighbourhood_pars_path,
    measure_id,
    neighbourhood_id,
    apply_measure=True,
):
    """Reads parameters for model initialization by calling "read_parameter_base" to read parameters from neighbourhood
    configuration file, calling "read_parameter_measure" to read parameters from measure configuration file, and
    computing area of xx without measure with given parameters.

    Args:
        stat1_inp (string): path of neighbourhood configuration file
        measures_path (string): CSV with the parameters for the measures
        neighbourhood_pars_path (string): CSV with the parameters for the neighbourhood types
        measure_id (string): id of measure
        neighbourhood_id (int): id of neighbourhood type
        apply_measure (int): _

    Returns:
        (dictionary): A dictionary of all necessary parameters to initialize a model

    """
    # TODO consolidate with read_parameters above, or possibly eliminate
    cf = toml.load(stat1_inp, _dict=dict)
    # Edit the parameters in the catchment configuration accordingly to the neighbourhood type
    neighbourhood_pars = pd.read_csv(neighbourhood_pars_path)
    idx_neighbourhood = np.where(neighbourhood_pars["id_type"] == neighbourhood_id)[0][
        0
    ]
    for key in neighbourhood_pars:
        cf[key] = neighbourhood_pars[key][idx_neighbourhood]

    parameter_base = read_parameter_base(cf)
    parameter_measure = read_parameter_measure_csv(
        measures_path, measure_id, parameter_base, apply_measure
    )

    d = {
        "pr_no_meas_area": parameter_base["tot_pr_area"]
        - parameter_measure["pr_meas_area"],
        "cp_no_meas_area": parameter_base["tot_cp_area"]
        - parameter_measure["cp_meas_area"],
        "op_no_meas_area": parameter_base["tot_op_area"]
        - parameter_measure["op_meas_area"],
        "up_no_meas_area": parameter_base["tot_up_area"]
        - parameter_measure["up_meas_area"],
        "uz_no_meas_area": parameter_base["tot_uz_area"]
        - parameter_measure["uz_meas_area"],
        "gw_no_meas_area": parameter_base["tot_gw_area"]
        - parameter_measure["gw_meas_area"],
        "swds_no_meas_area": parameter_base["tot_swds_area"]
        - parameter_measure["swds_meas_area"],
        "mss_no_meas_area": parameter_base["tot_mss_area"]
        - parameter_measure["mss_meas_area"],
        "ow_no_meas_area": parameter_base["tot_ow_area"]
        - parameter_measure["ow_meas_area"],
    }
    rv = {**parameter_base, **parameter_measure, **d}
    return rv


def read_parameters_exception(
    stat1_inp,
    measures_path,
    measures_exception_path,
    neighbourhood_pars_path,
    measure_title,
    neighbourhood_id,
    apply_measure,
):
    """Reads parameters for model initialization by calling "read_parameter_base" to read parameters from neighbourhood
    configuration file, calling "read_parameter_measure" to read parameters from measure configuration file, and
    computing area of xx without measure with given parameters.

    Args:
        stat1_inp (string): path of neighbourhood configuration file
        measures_path (string): CSV with the parameters for the measures
        measures_exception_path (string): XSLX with the parameters for the measures which are implemented by adjusting the catchment properties
        neighbourhood_pars_path (string): CSV with the parameters for the neighbourhood types
        measure_title (string): name of the measure
        neighbourhood_id (int): id of neighbourhood type
        apply_measure (bool): Must be False. Exception measures change the
            catchment directly instead of applying a separate CSV measure.

    Returns:
        (dictionary): A dictionary of all necessary parameters to initialize a model

    """
    if apply_measure:
        raise ValueError("Exception measures require apply_measure=False")

    cf = toml.load(stat1_inp, _dict=dict)
    # Edit the parameters in the catchment configuration accordingly to the neighbourhood type
    neighbourhood_pars = pd.read_csv(neighbourhood_pars_path)
    idx_neighbourhood = np.where(neighbourhood_pars["id_type"] == neighbourhood_id)[0][
        0
    ]
    for key in neighbourhood_pars:
        cf[key] = neighbourhood_pars[key][idx_neighbourhood]

    measures_exception = pd.read_excel(measures_exception_path, sheet_name=None)
    for key in measures_exception[measure_title]:
        if key == "title":
            pass
        else:
            if key in cf:
                cf[key] = measures_exception[measure_title][key][0]
            elif key == "change_op_to_up":
                if measures_exception[measure_title][key][0]:
                    cf["up_frac"] += cf["op_frac"]
                    cf["op_frac"] = 0
                else:
                    pass
            elif key == "extra_ow_height":
                cf["storcap_ow"] += measures_exception[measure_title][key][0]
            elif key == "extra_ow_frac":
                cf["up_frac"] -= measures_exception[measure_title][key][0]
                cf["ow_frac"] += measures_exception[measure_title][key][0]

    parameter_base = read_parameter_base(cf)
    parameter_measure = read_parameter_measure_csv(
        measures_path, None, parameter_base, apply_measure=False
    )
    parameter_measure["title"] = measures_exception[measure_title]["title"][0]

    d = {
        "pr_no_meas_area": parameter_base["tot_pr_area"]
        - parameter_measure["pr_meas_area"],
        "cp_no_meas_area": parameter_base["tot_cp_area"]
        - parameter_measure["cp_meas_area"],
        "op_no_meas_area": parameter_base["tot_op_area"]
        - parameter_measure["op_meas_area"],
        "up_no_meas_area": parameter_base["tot_up_area"]
        - parameter_measure["up_meas_area"],
        "uz_no_meas_area": parameter_base["tot_uz_area"]
        - parameter_measure["uz_meas_area"],
        "gw_no_meas_area": parameter_base["tot_gw_area"]
        - parameter_measure["gw_meas_area"],
        "swds_no_meas_area": parameter_base["tot_swds_area"]
        - parameter_measure["swds_meas_area"],
        "mss_no_meas_area": parameter_base["tot_mss_area"]
        - parameter_measure["mss_meas_area"],
        "ow_no_meas_area": parameter_base["tot_ow_area"]
        - parameter_measure["ow_meas_area"],
    }
    rv = {**parameter_base, **parameter_measure, **d}
    return rv


def check_parameters(dict_param):
    """Especially used in batch_run_measure() when the simulation switches from "with measure" cases to "without measure",
    i.e. the baseline case, in order to make sure all area-related parameters are correctly modified accordingly.

    Args:
        dict_param (dictionary): a dictionary of parameters to initialize a model, which needs to be checked.

    Returns:
        (dictionary): A dictionary of all necessary parameters to initialize a model

    """
    if dict_param["measure_applied"]:
        return dict_param
    else:
        # update area-related parameters:
        # measure inflow area
        dict_param["pr_meas_inflow_area"] = dict_param[
            "cp_meas_inflow_area"
        ] = dict_param["op_meas_inflow_area"] = dict_param[
            "up_meas_inflow_area"
        ] = dict_param["ow_meas_inflow_area"] = 0.0
        dict_param["tot_meas_inflow_area"] = 0.0
        # area of xx with measure
        dict_param["pr_meas_area"] = dict_param["cp_meas_area"] = dict_param[
            "op_meas_area"
        ] = dict_param["up_meas_area"] = dict_param["uz_meas_area"] = dict_param[
            "gw_meas_area"
        ] = dict_param["swds_meas_area"] = dict_param["mss_meas_area"] = dict_param[
            "ow_meas_area"
        ] = 0.0
        # area of interception layer, top storage layer, and bottom storage layer of measure
        dict_param["tot_meas_area"] = dict_param["top_meas_area"] = dict_param[
            "btm_meas_area"
        ] = 0.0
        # print(dict_param)

        # dictionary of area of xx without measure
        d = {
            "pr_no_meas_area": dict_param["tot_pr_area"] - dict_param["pr_meas_area"],
            "cp_no_meas_area": dict_param["tot_cp_area"] - dict_param["cp_meas_area"],
            "op_no_meas_area": dict_param["tot_op_area"] - dict_param["op_meas_area"],
            "up_no_meas_area": dict_param["tot_up_area"] - dict_param["up_meas_area"],
            "uz_no_meas_area": dict_param["tot_uz_area"] - dict_param["uz_meas_area"],
            "gw_no_meas_area": dict_param["tot_gw_area"] - dict_param["gw_meas_area"],
            "swds_no_meas_area": dict_param["tot_swds_area"]
            - dict_param["swds_meas_area"],
            "mss_no_meas_area": dict_param["tot_mss_area"]
            - dict_param["mss_meas_area"],
            "ow_no_meas_area": dict_param["tot_ow_area"] - dict_param["ow_meas_area"],
        }
        # updates dict_param with values in d
        rv = {**dict_param, **d}
        return rv
