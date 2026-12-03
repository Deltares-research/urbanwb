from collections import OrderedDict

from urbanwb.closedpaved import ClosedPaved
from urbanwb.groundwater import Groundwater
from urbanwb.utils.calculators import gwlcalc
from urbanwb.measure import Measure
from urbanwb.openpaved import OpenPaved
from urbanwb.openwater import OpenWater
from urbanwb.pavedroof import PavedRoof
from urbanwb.utils.selectors import soil_selector
from urbanwb.sewersystem import SewerSystem
from urbanwb.unpaved import Unpaved
from urbanwb.unsaturatedzone import UnsaturatedZone


class UrbanwbModel:
    """Creates an instance of UrbanwbModel class which consists of all eight components namely paved roof,  closed paved,
    open paved, unpaved, unsaturated zone, groundwater, sewer system and open water together with measure module.
    Iterates __next__() as time stepping to get solutions for all time steps.

    Args:
        dict_param (dictionary): A dictionary of necessary parameters read from neighbourhood config file and measure
        config file to initialize a model instance

    """

    def __init__(self, dict_param):
        self.param = dict_param
        self.pavedroof = PavedRoof(**self.param)
        self.closedpaved = ClosedPaved(**self.param)
        self.openpaved = OpenPaved(**self.param)
        self.unpaved = Unpaved(**self.param)
        self.unsaturatedzone = UnsaturatedZone(
            theta_uz_t0=soil_selector(self.param["soiltype"], self.param["croptype"])[
                gwlcalc(self.param["gwl_t0"])[2]
            ]["moist_cont_eq_rz[mm]"],
            **self.param,
        )
        self.groundwater = Groundwater(**self.param)
        self.sewersystem = SewerSystem(**self.param)
        self.openwater = OpenWater(**self.param)
        self.measure = Measure(k_sat_uz=self.unsaturatedzone.k_sat_uz, **self.param)

    def __iter__(self):
        return self

    def __next__(
        self,
        p_atm,
        e_pot_ow,
        ref_grass,
        lst_prevt,
    ):
        """Calculates storage, fluxes, coefficients and other related results at current time step."""
        try:
            pr_sol = self.pavedroof.sol(p_atm=p_atm, e_pot_ow=e_pot_ow)
            cp_sol = self.closedpaved.sol(p_atm=p_atm, e_pot_ow=e_pot_ow)
            op_sol = self.openpaved.sol(
                p_atm=p_atm, e_pot_ow=e_pot_ow, delta_t=self.param["delta_t"]
            )
            up_sol = self.unpaved.sol(
                p_atm=p_atm,
                e_pot_ow=e_pot_ow,
                r_pr_up=pr_sol["r_pr_up"],
                r_cp_up=cp_sol["r_cp_up"],
                r_op_up=op_sol["r_op_up"],
                theta_uz_prevt=lst_prevt["theta_uz"],
                pr_no_meas_area=self.param["pr_no_meas_area"],
                cp_no_meas_area=self.param["cp_no_meas_area"],
                op_no_meas_area=self.param["op_no_meas_area"],
                ow_no_meas_area=self.param["ow_no_meas_area"],
                delta_t=self.param["delta_t"],
            )
            meas_sol = self.measure.sol(
                p_atm=p_atm,
                e_pot_ow=e_pot_ow,
                r_pr_meas=pr_sol["r_pr_meas"],
                r_cp_meas=cp_sol["r_cp_meas"],
                r_op_meas=op_sol["r_op_meas"],
                r_up_meas=up_sol["r_up_meas"],
                pr_no_meas_area=self.param["pr_no_meas_area"],
                cp_no_meas_area=self.param["cp_no_meas_area"],
                op_no_meas_area=self.param["op_no_meas_area"],
                up_no_meas_area=self.param["up_no_meas_area"],
                gw_no_meas_area=self.param["gw_no_meas_area"],
                gwl_prevt=lst_prevt["gwl"],
                delta_t=self.param["delta_t"],
            )
            uz_sol = self.unsaturatedzone.sol(
                i_up_uz=up_sol["i_up_uz"],
                meas_uz=meas_sol["q_meas_uz"],
                tot_meas_area=self.param["tot_meas_area"],
                e_ref=ref_grass,
                gwl_prevt=lst_prevt["gwl"],
                delta_t=self.param["delta_t"],
            )
            gw_sol = self.groundwater.sol(
                p_uz_gw=uz_sol["p_uz_gw"],
                uz_no_meas_area=self.param["uz_no_meas_area"],
                p_op_gw=op_sol["p_op_gw"],
                op_no_meas_area=self.param["op_no_meas_area"],
                tot_meas_area=self.param["tot_meas_area"],
                meas_gw=meas_sol["q_meas_gw"],
                owl_prevt=lst_prevt["owl"],
                delta_t=self.param["delta_t"],
            )
            if self.groundwater._p_uz_gw != uz_sol["p_uz_gw"]:
                self.unsaturatedzone.limit_capillary_rise(
                    uz_sol, self.groundwater._p_uz_gw
                )
            ss_sol = self.sewersystem.sol(
                # make sure we don't include disconnected areas
                pr_no_meas_area=self.param["pr_no_meas_area"]
                * (1 - self.pavedroof.discfrac_pr),
                cp_no_meas_area=self.param["cp_no_meas_area"]
                * (1 - self.closedpaved.discfrac_cp),
                op_no_meas_area=self.param["op_no_meas_area"]
                * (1 - self.openpaved.discfrac_op),
                r_pr_swds=pr_sol["r_pr_swds"],
                r_cp_swds=cp_sol["r_cp_swds"],
                r_op_swds=op_sol["r_op_swds"],
                r_pr_mss=pr_sol["r_pr_mss"],
                r_cp_mss=cp_sol["r_cp_mss"],
                r_op_mss=op_sol["r_op_mss"],
                meas_swds=meas_sol["q_meas_swds"],
                meas_mss=meas_sol["q_meas_mss"],
                ow_no_meas_area=self.param["ow_no_meas_area"],
                tot_meas_area=self.param["tot_meas_area"],
            )
            ow_sol = self.openwater.sol(
                p_atm=p_atm,
                e_pot_ow=e_pot_ow,
                r_up_ow=up_sol["r_up_ow"],
                d_gw_ow=gw_sol["d_gw_ow"],
                q_swds_ow=ss_sol["q_swds_ow"],
                q_mss_ow=ss_sol["q_mss_ow"],
                so_swds_ow=ss_sol["so_swds_ow"],
                so_mss_ow=ss_sol["so_mss_ow"],
                meas_ow=meas_sol["q_meas_ow"],
                up_no_meas_area=self.param["up_no_meas_area"],
                gw_no_meas_area=self.param["gw_no_meas_area"],
                swds_no_meas_area=self.param["swds_no_meas_area"],
                mss_no_meas_area=self.param["mss_no_meas_area"],
                tot_meas_area=self.param["tot_meas_area"],
                tot_area=self.param["tot_area"],
                delta_t=self.param["delta_t"],
            )
            if self.openwater._d_gw_ow != gw_sol["d_gw_ow"]:
                self.groundwater.limit_recharge_from_open_water(
                    gw_sol,
                    self.openwater._d_gw_ow,
                    self.param["uz_no_meas_area"],
                )
                if self.groundwater._p_uz_gw != uz_sol["p_uz_gw"]:
                    self.unsaturatedzone.limit_capillary_rise(
                        uz_sol, self.groundwater._p_uz_gw
                    )
                ow_sol["sum_d_ow"] = (
                    gw_sol["d_gw_ow"]
                    * self.param["gw_no_meas_area"]
                    / self.param["ow_no_meas_area"]
                )
            merged_dict = OrderedDict(
                dict(
                    **pr_sol,
                    **cp_sol,
                    **op_sol,
                    **up_sol,
                    **uz_sol,
                    **gw_sol,
                    **ss_sol,
                    **ow_sol,
                    **meas_sol,
                )
            )
        except IndexError:
            raise StopIteration
        return merged_dict
