"""Backward-compatible storage-discharge-frequency analysis imports."""

import fire

from urbanwb.utils.sdf import (
    SDF_Curve,
    SDF_curve2,
    get_segment_index,
    plot_sdf_curve,
    running_counter,
)

if __name__ == "__main__":
    fire.Fire()
