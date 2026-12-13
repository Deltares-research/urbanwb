import bisect
import logging
from pathlib import Path

import fire
import numpy as np
import pandas as pd

from urbanwb.io import check_parameters, read_inputdata, read_parameters
from urbanwb.runner import running
from urbanwb.sdf_curve import SDF_curve2, get_segment_index
from urbanwb.setlogger import setuplog


def save_to_csv(dyn_inp, stat1_inp, stat2_inp, output_filename, *args, save_all=True):
    """Runs the simulation with three files (csv file of time series, configuration files of neighbourhood(base) and
    measure) and saves results in a csv file with the specified output path.

    Args:
        dyn_inp (string): the filename of the dynamic input data of precipitation and evaporation
        stat1_inp (string): the filename of the static form of general parameters
        stat2_inp (string): the filename of the static form of measure parameters
        output_filename (string): the filename of the output file of solutions
        *args (strings): specified selected results to be saved
        save_all (bool): save all results when True, save specified selected results when False

    Returns:
        A csv file of all (or part of) computed results

    """
    outdir = Path(output_filename).parent
    outdir.mkdir(parents=True, exist_ok=True)

    loggingfilename = "".join(list(output_filename)[:-4]) + ".log"
    logger = setuplog(loggingfilename, "STC_logger", thelevel=logging.INFO)

    input_data = read_inputdata(dyn_inp)
    dict_param = read_parameters(stat1_inp, stat2_inp)
    rv = running(input_data, dict_param)
    df = rv[0]
    wbc_statistics = rv[1]
    # logging the water balance for entire model
    logger.info(f"Entire model: {wbc_statistics[0]}")
    # logging the water balance for measure itself
    logger.info(f"Measure itself: {wbc_statistics[1]}")

    # if measure is applied, logging the water balance for measure inflow area
    if dict_param["tot_meas_area"] != 0:
        logger.info(f"Measure inflow area: {wbc_statistics[2]}")

    # if warning messages is not empty, logging the warning message
    if len(wbc_statistics[3]) != 0:
        logger.warning(wbc_statistics[3])

    # logging the info regarding saving
    if save_all:
        msg = f"Saving all results to {output_filename}..."
    else:
        msg = f"Saving results {args} to {output_filename}..."
    logger.info(msg)
    print(msg)

    if save_all:
        df.to_csv(output_filename, index=True)
    else:
        header = ["Date", "P_atm", "E_pot_OW", "Ref.grass"]
        header.extend(list(args))
        df.to_csv(output_filename, index=True, columns=header)


def batch_run_measure(
    dyn_inp,
    stat1_inp,
    stat2_inp,
    dyn_out,
    varkey,
    vararrlist1,
    correspvarkey=None,
    vararrlist2=None,
    baseline_variable="r_op_swds",
    variable_to_save="q_meas_swds",
):
    """For one type of measure, run a batch of simulations with different values for one (or two) parameter(s)

    Args:
        dyn_inp (str): path to the precipitation and evaporation time series.
        stat1_inp (str): path to the general parameter file.
        stat2_inp (str): path to the measure parameter file.
        dyn_out (str): path to the output CSV file.
        varkey (str): name of the parameter to vary.
        vararrlist1 (list): values for `varkey`, one per simulation.
        correspvarkey (str, optional): name of a second parameter to vary.
        vararrlist2 (list, optional): values for `correspvarkey`, paired in order with `vararrlist1`.
        baseline_variable (str): output variable for the run without the measure.
        variable_to_save (str): output variable for each measure run, scaled by the ratio of
            measure area to measure inflow area.

    Usage:
    use in the cmd: python -m urbanwb.main batch_run_measure timeseries.csv stat1.ini stat2.ini results.csv storcap_btm_meas [20,30,40]

    """
    loggingfilename = "".join(list(dyn_out)[:-4]) + ".log"
    logger = setuplog(loggingfilename, "BRM_logger", thelevel=logging.INFO)
    inputdata = read_inputdata(dyn_inp)
    dict_param = read_parameters(stat1_inp, stat2_inp)

    # can delete this fraction if necessary.
    date = inputdata["date"]
    iters = np.shape(date)[0]
    dt = dict_param["delta_t"]
    num_year = round((dt * iters) / 365)
    print(f"Total year of the input time series is {num_year} year")
    nameofmeasure = dict_param["title"]
    msg_nameofmeasure = f"Current running {nameofmeasure}"
    logger.info(msg_nameofmeasure)
    print(msg_nameofmeasure)
    print("\n")
    database = []
    if correspvarkey is not None:
        for a, b in zip(vararrlist1, vararrlist2):
            dict_param[varkey] = a
            dict_param[correspvarkey] = b
            measure_area_info = dict_param["tot_meas_area"]
            measure_inflow_area_info = dict_param["tot_meas_inflow_area"]
            msg = (
                f"Case with measure: {varkey}={a}, {correspvarkey}={b}, measure area={measure_area_info}, "
                f"inflow area={measure_inflow_area_info}"
            )
            print(msg)
            rv = running(inputdata, dict_param)
            database.append(
                pd.DataFrame(rv[0])[variable_to_save]
                * dict_param["tot_meas_area"]
                / dict_param["tot_meas_inflow_area"]
            )
            logger.info(msg)
            wbc_statistics = rv[1]
            logger.info(f"Entire model: {wbc_statistics[0]}")
            logger.info(f"Measure itself: {wbc_statistics[1]}")
            logger.info(f"Measure inflow area: {wbc_statistics[2]}")
            print("------" * 8)
            print("\n" * 2)
    else:
        for a in vararrlist1:
            dict_param[varkey] = a
            measure_area_info = dict_param["tot_meas_area"]
            measure_inflow_area_info = dict_param["tot_meas_inflow_area"]
            msg = f"Case with measure: {varkey}={a},measure area={measure_area_info}, inflow area={measure_inflow_area_info}"
            print(msg)
            rv = running(inputdata, dict_param)
            database.append(
                pd.DataFrame(rv[0])[variable_to_save]
                * dict_param["tot_meas_area"]
                / dict_param["tot_meas_inflow_area"]
            )
            logger.info(msg)
            wbc_statistics = rv[1]
            logger.info(f"Entire model: {wbc_statistics[0]}")
            logger.info(f"Measure itself: {wbc_statistics[1]}")
            logger.info(f"Measure inflow area: {wbc_statistics[2]}")
            print("------" * 8)
            print("\n" * 2)

    df = pd.DataFrame(database, index=list(vararrlist1))
    df = df.T
    df.insert(0, "Date", date)
    df.insert(1, "P_atm", inputdata["P_atm"])

    dict_param["measure_applied"] = False
    msg = "Case without measure: Baseline"
    print(msg)
    rv = running(inputdata, check_parameters(dict_param))
    baseline_runoff = pd.DataFrame(rv[0])[baseline_variable]
    logger.info(msg)
    wbc_statistics = rv[1]
    logger.info(f"Entire model: {wbc_statistics[0]}")
    logger.info(f"Measure itself: {wbc_statistics[1]}")
    # logger.info(f"Measure' impact over measure inflow area: {wbc_statistics[2]}")
    print("------" * 8)
    df.insert(2, "Baseline", baseline_runoff)
    outdir = Path(dyn_out).parent
    outdir.mkdir(parents=True, exist_ok=True)
    df.to_csv(dyn_out, index=True)


def batch_run_sdf(
    dyn_inp,
    stat1_inp,
    stat2_inp,
    dyn_out,
    q_list,
    baseline_q=None,
    arithmetic_progression=False,
):
    """Batch run function mainly designed for getting the database for sdf_curve.

    Args:
        dyn_inp (string): the filename of the inputdata of precipitation and evaporation
        stat1_inp (string): the filename of the static form of general parameters
        stat2_inp (string): the filename of the static form of measure parameters
        dyn_out (string): the filename of the output file of solutions
        q_list (float): a list of values to update "q_ow_out_cap"
        baseline_q (float): default baseline q is mean daily rainfall if baseline_q not explicitly defined
        arithmetic_progression (bool): default is False meaning q_list is a list of random number; when explicitly
        defined True, q_list is (min,max,steps)

    """
    outdir = Path(dyn_out).parent
    outdir.mkdir(parents=True, exist_ok=True)

    # ensure q_list are sorted floats
    q_list = sorted(map(float, q_list))

    # TODO reduce printing
    # determine logfile name based on outputfile name
    loggingfilename = "".join(list(dyn_out)[:-4]) + ".log"
    logger = setuplog(loggingfilename, "BRSDF_logger", thelevel=logging.INFO)
    input_data = read_inputdata(dyn_inp)
    dict_param = read_parameters(stat1_inp, stat2_inp)

    rank_database = []
    iters = len(input_data["date"])
    dt = dict_param["delta_t"]
    mean_daily_rainfall = np.mean(input_data["P_atm"]) / dt
    num_year = round((dt * iters) / 365)
    print(f"The length of input time series is around {num_year} year")
    print(f"Mean daily rainfall is {mean_daily_rainfall:.2f} mm/d")
    print("First, do baseline run:")

    if baseline_q is None:
        baseline_q = mean_daily_rainfall
        msg0 = f"Baseline pumping capacity is by default set as mean daily rainfall {mean_daily_rainfall:.2f} mm/d to make fixed marks"
    else:
        baseline_q = float(baseline_q)
        msg0 = f"Baseline pumping capacity is {baseline_q} mm/d to make fixed marks"

    logger.info(msg0)
    print(msg0)

    # perform baseline run
    dict_param["q_ow_out_cap"] = baseline_q
    owl_data = np.append(
        running(input_data, dict_param)[0]["owl"], 0
    )  # extra 0 at the end
    owl_baseline = np.ones(len(owl_data)) * dict_param["ow_level"] - owl_data
    segment_marks = get_segment_index(owl_baseline)
    k_base = SDF_curve2(segment_marks, owl_data, ow_level=dict_param["ow_level"])
    rank_database.append(k_base.ranking)
    # print(segment_marks)
    print("-----" * 8)
    if not arithmetic_progression:  # if it is random number to type in.
        if baseline_q not in q_list:
            bisect.insort(q_list, baseline_q)
        print(f"q value to batch run: {q_list}")
        for q in q_list:
            dict_param["q_ow_out_cap"] = q
            msg1 = f"Running: pumping capacity from open water to outside is {q} mm/d over entire area"
            print(msg1)
            logger.info(msg1)
            rv = running(input_data, dict_param)
            wbc_statistics = rv[1]
            # logging the water balance for entire model
            logger.info(f"Entire model: {wbc_statistics[0]}")
            # logging the water balance for measure itself
            logger.info(f"Measure itself: {wbc_statistics[1]}")
            # if measure is applied, logging the water balance for measure inflow area
            if dict_param["tot_meas_area"] != 0:
                logger.info(f"Measure inflow area: {wbc_statistics[2]}")
            # if warning messages is not empty, logging the warning message
            if len(wbc_statistics[3]) != 0:
                logger.warning(wbc_statistics[3])
            owl_data = pd.DataFrame(rv[0])["owl"]
            k = SDF_curve2(segment_marks, owl_data, ow_level=dict_param["ow_level"])
            rank_database.append(k.ranking)
            msg2 = f"Maximum storage height above target water level over open water for Q = {q} mm/d is {k.ranking[0]:.4f} m"
            print(msg2)
            logger.info(msg2)
            print("-----" * 8)

        name_of_index = [f"baseline_{baseline_q}", *q_list]
        df = pd.DataFrame(rank_database, index=name_of_index)
        df.T.to_csv(dyn_out, index=True)

    else:  # if we type in an arithmetic progression
        if len(q_list) != 3:
            raise SystemExit("Please type in min, max, steps.")
        q_list = list(
            np.arange(q_list[0], q_list[1] + 1, (q_list[1] - q_list[0]) / q_list[2])
        )
        if baseline_q not in q_list:
            bisect.insort(q_list, baseline_q)

        print(f"q value to batch run are {q_list}")
        for q in q_list:
            dict_param["q_ow_out_cap"] = q
            msg1 = f"Running: pumping capacity from open water to outside is {q} mm/d over entire area"
            print(msg1)
            logger.info(msg1)
            rv = running(input_data, dict_param)
            wbc_statistics = rv[1]
            # logging the water balance for entire model
            logger.info(f"Entire model: {wbc_statistics[0]}")
            # logging the water balance for measure itself
            logger.info(f"Measure itself: {wbc_statistics[1]}")
            # if measure is applied, logging the water balance for measure inflow area
            if dict_param["tot_meas_area"] != 0:
                logger.info(f"Measure inflow area: {wbc_statistics[2]}")
            # if warning messages is not empty, logging the warning message
            if len(wbc_statistics[3]) != 0:
                logger.warning(wbc_statistics[3])
            owl_data = pd.DataFrame(rv[0])["owl"]
            k = SDF_curve2(segment_marks, owl_data, ow_level=dict_param["ow_level"])
            rank_database.append(k.ranking)
            msg2 = f"Maximum storage height above target water level over open water for Q = {q} mm/d is {k.ranking[0]:.4f} m"
            print(msg2)
            logger.info(msg2)
            print("-----" * 8)

        name_of_index = [f"baseline_{baseline_q}", *list(q_list)]
        df = pd.DataFrame(rank_database, index=name_of_index)
        df.T.to_csv(dyn_out, index=True)


if __name__ == "__main__":
    # provide an auto generated cli based on the functions in this file
    fire.Fire()
