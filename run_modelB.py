"""
Entry script to run Model B inheritance sweeps and generate all figures.

Usage:
    python run_modelB.py
"""

from modelB_modular_pkg.config import default_parameters
from modelB_modular_pkg.sweeps import run_inheritance_sweep, summarize_inheritance_sweep
from modelB_modular_pkg.plotting import (
    plot_bar,
    plot_MI_trajectories_all,
    plot_fitness_trajectories_all,
)


def main():

    # ----------------------------------------------------------
    # LOAD PARAMETERS & AFFINITY MATRICES
    # ----------------------------------------------------------
    params = default_parameters()
    inherit_probs = params["inherit_probs"]

    aff = params["motif_affinity_matrix"]
    no_aff = params["motif_affinity_matrix_no_aff"]

    # ----------------------------------------------------------
    # RUN SWEEPS
    # ----------------------------------------------------------
    fit_aff, MI_aff = run_inheritance_sweep(
        inherit_probs, aff, params,
        label="selective interaction",
        seed_offset=0
    )

    fit_noaff, MI_noaff = run_inheritance_sweep(
        inherit_probs, no_aff, params,
        label="non-selective interaction",
        seed_offset=2000
    )

    # ----------------------------------------------------------
    # SUMMARIZE RESULTS
    # ----------------------------------------------------------
    final_dfits_aff, final_dmis_aff = summarize_inheritance_sweep(
        fit_aff, MI_aff, inherit_probs,
        label="selective interaction"
    )

    final_dfits_noaff, final_dmis_noaff = summarize_inheritance_sweep(
        fit_noaff, MI_noaff, inherit_probs,
        label="non-selective interaction"
    )

    # ----------------------------------------------------------
    # BAR PLOTS
    # ----------------------------------------------------------
    plot_bar(
        inherit_probs,
        final_dfits_aff,
        [0] * len(inherit_probs),
        ylabel="ΔFitness",
        title="selective interaction",
        ylim=(-1, 7)
    )

    plot_bar(
        inherit_probs,
        final_dmis_aff,
        [0] * len(inherit_probs),
        ylabel="ΔMI (bits)",
        title="selective interaction",
        ylim=(0, 0.45)
    )

    plot_bar(
        inherit_probs,
        final_dfits_noaff,
        [0] * len(inherit_probs),
        ylabel="ΔFitness",
        title="non-selective interaction",
        ylim=(-1, 7)
    )

    plot_bar(
        inherit_probs,
        final_dmis_noaff,
        [0] * len(inherit_probs),
        ylabel="ΔMI (bits)",
        title="non-selective interaction",
        ylim=(0, 0.45)
    )

    # ----------------------------------------------------------
    # MI TRAJECTORIES
    # ----------------------------------------------------------
    plot_MI_trajectories_all(
        MI_aff,
        inherit_probs,
        title_suffix="selective interaction",
        ylim=(0.25, 0.60)
    )

    plot_MI_trajectories_all(
        MI_noaff,
        inherit_probs,
        title_suffix="non-selective interaction",
        ylim=(0.05, 0.60)
    )

    # ----------------------------------------------------------
    # FITNESS TRAJECTORIES
    # ----------------------------------------------------------
    plot_fitness_trajectories_all(
        fit_aff,
        inherit_probs,
        title_suffix="selective interaction",
        ylim=(30, 40)
    )

    plot_fitness_trajectories_all(
        fit_noaff,
        inherit_probs,
        title_suffix="non-selective interaction",
        ylim=(26, 40)
    )


if __name__ == "__main__":
    main()
   