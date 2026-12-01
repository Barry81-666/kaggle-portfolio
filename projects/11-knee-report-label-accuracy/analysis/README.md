# Reproduce the public-label study

I compare agreement between public report-label sources, test a no-gold-standard model, and simulate how label errors bias AUC. Start with the [results report](../report.md), [project page](../) and [analysis plan](SAP.md). The [research decisions](DECISIONS.md) distinguish the primary design from the clustering and interval-method comparisons I added after seeing the results.

## Environment and acquisition

Run from this directory using R 4.5.1. Restore and load the project library:

```r
install.packages("renv") # Once, if needed.
renv::restore(project = ".", prompt = FALSE)
renv::load(project = ".")
```

Set an **external** data directory. The downloader retrieves five versioned label files from the public Kaggle API.

```sh
export RSNA_PUBLIC_DATA="/absolute/path/outside-this-repository/rsna-public"
Rscript -e 'renv::load(); source("R/00_download.R")' --metadata
Rscript -e 'renv::load(); source("R/00_download.R")' --labels
```

The selected files are in [datasets.csv](datasets.csv); only `primary_candidate` rows are used. Check downloaded hashes against [source_files.csv](../results/source_files.csv). A changed file/version requires a new provenance record. The raw schema permits identifiers for local alignment, 12 scores, and allowlisted confidence/verdict columns. It excludes reports and metadata.

Before running the primary analyses in a fresh environment, write the local run record for the [v1.2 plan](SAP.md). The `sap_commit` value identifies the plan in the original run records.

```r
dest <- Sys.getenv("RSNA_PUBLIC_DATA")
jsonlite::write_json(
  list(
    approved = TRUE,
    sap_commit = "968c2a9cdb3be5978bbeed5128bad8ba843985f9",
    approved_on = "2026-10-28"
  ),
  file.path(dest, "sap-approval.json"),
  auto_unbox = TRUE
)
```

## Tests and execution

In the activated R session, run:

```r
source("tests/test-foundation.R")
source("tests/test-label-patterns.R")
source("tests/test-latent.R")
source("tests/test-paired.R")
source("tests/test-intervals.R")
source("R/21_label_analysis.R")
source("R/23_fit_labels.R")
source("R/32_run_simulation.R")
source("R/40_figures.R")
# Exploratory additions made after examining the primary results.
source("R/24_source_clusters.R")
source("R/34_interval_sensitivity.R")
source("R/41_review_figures.R")
knitr::knit("../report.qmd", output="../report.md", quiet=TRUE)
```

The published Markdown report was generated with **knitr**. `report.qmd` is the source; its GFM frontmatter also permits a Quarto rendering where available. Tables are regenerated from aggregate CSVs. Review the narrative numbers after changing inputs or scenarios.

| Stage | Implemented and executed |
| --- | --- |
| Agreement between label sources | Joint bootstrap; known/unknown denominators; Cohen/Fleiss kappa, PABAK; majority-disagreement summaries; prespecified threshold/unknown sensitivities |
| Testing a no-gold-standard model | Native-R constrained Gibbs sampler; 12 findings × 3 accuracy priors × 4 chains; convergence and posterior predictive diagnostics |
| How label errors bias AUC | Four baseline scenarios; naive, oracle-corrected and independent expert-n58 estimates; paired bootstrap intervals; bias, RMSE, coverage, ordering, failures and MCSE |
| Exploratory comparisons | Source clustering and 1,000 joint-bootstrap stability checks; 4,000 expert-sample interval comparisons, with up to 1,999 bootstrap draws |
| Reporting | Aggregate tables, seven figures and rendered English report |

The [latent model](R/22_latent_model.R) uses a positive-average-Youden orientation constraint. Its outputs describe model fit. The misclassification simulation uses the parameter grid in the v1.2 plan.

Raw/aligned labels, study IDs, sampler draws and Monte Carlo replicates stay outside the checkout. Per-run JSON records contain seeds, the SAP commit and elapsed analysis time. The released outputs are aggregate CSVs and figures.

## Analysis supplement

The [v1.4 run instructions](v1.4/RUN.md) cover the exploratory definition alignment and majority-reference simulation. [Software checks](CHECKS.md) · [Research decisions](DECISIONS.md)
