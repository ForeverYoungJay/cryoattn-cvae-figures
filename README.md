# CryoAttn-CVAE figures

Temperature-conditioned prediction and inverse design for cryogenic alloys.

## Figure 1 · Model architecture

![CryoAttn-CVAE architecture](fig01_architecture.png)

The forward model encodes alloy composition and processing separately. Temperature and test context enter through a condition query over the material representation. The inverse-design panel shows how target-conditioned latent samples seed a search whose decoded candidates are screened and scored. E2 evaluates the forward model.

[Editable SVG](fig01_architecture.svg) · [PDF](fig01_architecture.pdf)

## Figure 2 · E2 forward validation

![E2 out-of-fold prediction metrics](fig02_e2_validation.png)

Each seed pools predictions from five composition-grouped test folds across 1,763 tensile records. Each record contributes once per seed, with metrics evaluated on observed property labels. Markers and whiskers show the mean and one population standard deviation across five seeds. The 77 K subset selects the nominal 77 K measurements, and the ≤20 K subset includes 20 K. The all-temperature row includes both subsets.

The strongest R² in the displayed strata is for UTS at ≤20 K (0.711), with an MAE of 247.5 MPa. This evaluation uses held-out compositions. The tree-model baselines used a separate single holdout; a matched-fold comparison is needed before ranking methods.

[Editable SVG](fig02_e2_validation.svg) · [PDF](fig02_e2_validation.pdf) · [Source data](e2_summary.csv)

## Reproduce

Run `python plot_figures.py` with Matplotlib installed. The source CSV records the previously computed E2 summaries from 25 Raven test-prediction files. It contains aggregate metrics only, with no experimental records or model weights.
