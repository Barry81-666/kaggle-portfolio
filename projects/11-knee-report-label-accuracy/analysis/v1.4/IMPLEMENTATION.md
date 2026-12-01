# v1.4 implementation

The exploratory v1.4 plan was finalized locally before execution and published in full afterward. [Publication record](FREEZE_DEVIATION.md)

R's seed interface accepts signed 32-bit integers. Seed labels are reduced with `seed_label %% 2147483647`. Simulation cells use `20261029042 + 10000 * finding_index + scenario_index` before reduction, with indices in table order. The bootstrap uses label `20261029041`. Synthetic software tests use seed 814.

Bootstrap samples draw study indices jointly across findings. Each pairwise statistic then uses the fixed old/new-known eligibility rule for its finding, so the number eligible can vary by resample. Unknown values remain missing.

AUCs against both references use the same score ranks. On the common retained subset, the scripts check that the reference labels are identical before using the same AUC for both. Reference-versus-oracle ranking disagreement uses replicate orderings where both are definite, with ties and unavailable results counted separately.

The primary and sensitivity cells use their scenario-specific replicate counts. Individual-level inputs and replicate arrays are stored outside the repository. [Run instructions](RUN.md)
