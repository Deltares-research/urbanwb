from pathlib import Path

import pandas as pd


def save_scenario_outputs(
    output_name, neighbourhood_name, df_runoff, df_ftot, df_gw, df_evap
):
    df_runoff = df_runoff.sort_values(by="id").reset_index(drop=True)
    df_ftot = df_ftot.sort_values(by="id").reset_index(drop=True)
    df_gw = df_gw.sort_values(by="id").reset_index(drop=True)
    df_evap = df_evap.sort_values(by="id").reset_index(drop=True)

    output_file = output_name + " - %s.xlsx" % neighbourhood_name
    outdir = Path(output_file).parent
    outdir.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(output_file) as writer:
        df_runoff.to_excel(writer, sheet_name="Runoff factor", index=0)
        df_ftot.to_excel(writer, sheet_name="Ftot", index=0)
        df_gw.to_excel(writer, sheet_name="Groundwater recharge", index=0)
        df_evap.to_excel(writer, sheet_name="Evaporation", index=0)
