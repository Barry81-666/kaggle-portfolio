# SAP v1.4: documented label definitions and consensus-reference model selection

Exploratory extension, 2026-10-29. The v1.4 plan followed examination of the v1.2 and v1.3 results. It was finalized locally before execution and published in full afterward. [Publication record](FREEZE_DEVIATION.md)

## 1. Research questions

1. For labels that public documentation supports mapping to the same report-assertion target, how do agreement and positive fractions change on the same studies?
2. When model A inherits errors associated with the Steven/Pilkwang/Lixin group (G1), and B inherits errors associated with Dread/Yunus (G2), how does a five-source majority reference affect AUC and model choice? Does restricting evaluation to cases where both groups give the same definite label help, harm or leave selection unchanged?

The simulation represents scores associated with each group's label style. Within-group disagreement, label prevalence, inheritance strength and the latent truth mechanism can all affect model choice. The equal-true-AUC scenario measures directional preference.

## 2. Source documentation and execution record

The [execution manifest](freeze-manifest.json) records the local plan snapshot, including [definition-map.csv](definition-map.csv), [source-documents.csv](source-documents.csv), [simulation-scenarios.csv](simulation-scenarios.csv), and their readable tables. The scripts verify file hashes before proceeding.

Mappings use the public publisher descriptions retrieved on 2026-10-28. The analysis draws on the same five versioned label files as v1.2. Raw labels and replicate-level draws stay outside the repository. The released tables are aggregates.

## 3. Documented alignment

The primary target is an explicitly affirmed report abnormality, including mild/trace, rather than any textual mention. The secondary target is moderate-or-greater abnormality. [DEFINITION_MAPPING.md](DEFINITION_MAPPING.md) and the 120-row map document both targets for all combinations of twelve findings and five sources. Each publisher’s rule is applied across findings.

Primary any-affirmed mapping: Pilkwang YES/NO/UNK maps to 1/0/missing. Yunus 0.25, 0.55 and [0.90,1] map to 1; 0 maps to 0; 0.05, 0.50, absent values and undocumented numeric codes are missing. Moderate-or-greater uses only Yunus, with 0.25 recoded negative. Numeric code equality tolerance is 1e-8. Report counts of unknown and undocumented values without study identifiers. Unexpected verdict strings stop execution.

Steven, Dread and Lixin enter the five-source context table with their original operational codes. That table applies the documented mappings to Pilkwang and Yunus only. The simulation in section 5 uses the original codes for all five sources.

The analysis uses three alignable sources as the minimum count for considering a latent-class model. All twelve findings have two any-affirmed sources for paired agreement and one moderate-or-greater source for positive and missing fractions. The simple three-binary-indicator latent model is just identified and has zero response-pattern degrees of freedom for assessing fit.

For each eligible pair, use the intersection known under both old and new mappings, and compare observed agreement, Cohen kappa, discordance, positive fractions and their changes on that **same** sample. Report all original/new known counts separately. Undefined kappa remains undefined. Use 2,000 joint study-bootstrap resamples (seed 20261029041) for paired changes; require at least 80% valid draws for percentile intervals and disclose failures. Bootstrap cannot account for repeated patients because patient IDs are unavailable. The moderate-only source's fraction change uses the same before/after known sample.

## 4. Reference rules and the common-sample identity

Simulation calibration uses original v1.2 five-source-complete binary observations separately for each finding. Unknowns are excluded from the complete-case subset. The number excluded and resulting positive fractions are reported; conclusions concern this selected population. G1 contains Steven/Pilkwang/Lixin; G2 contains Dread/Yunus, fixed from the prior exploratory clustering.

- **Direct majority:** at least three of five labels are positive; otherwise negative. This odd-sized rule has no ties on complete cases.
- **Group-agreement filter:** G1 uses its strict 2-of-3 majority. G2 gives a label only when its two sources agree; a 1:1 split abstains. Keep a case only when G2 is definite and equals G1. The reference on retained cases is that common group label.

On retained cases, at least four of five sources support that common group label. Consequently the direct-majority label and group-agreement label are identical on every retained case. Their AUC, selected model and errors must be exactly equal on the common evaluable sample. Verify this as an exhaustive 32-pattern test and on every simulation replicate. Comparing full and retained samples therefore measures the change in the evaluated cases.

Report three panels: direct-majority evaluation on all simulated complete cases; direct-majority and group-agreement evaluation on the same retained cases (identity control); and synthetic-truth evaluation on all/retained cases to expose selection-induced changes. Report overall abstention, G2-tie versus between-group-disagreement reasons, retained n, and retained true prevalence. Reference AUC is undefined if either reference class is absent; truth AUC is undefined if either truth class is absent. All attempted replicates remain in failure denominators.

## 5. Empirically constrained simulation generator

Observed positive rates and pairwise agreement do not identify disease prevalence, source error rates or score-error dependence. The generator therefore reproduces the **entire observed five-source joint binary-pattern distribution** but varies the unobserved truth and score relationships. Truth and score parameters come from the scenario table.

For each finding, let p_l be the empirical frequency of each of 32 complete binary patterns, g1(l) the positive fraction among three G1 labels and g2(l) that among two G2 labels. Sample patterns with replacement from p_l. Primary n equals that finding's original five-source-complete sample size. If n<100 or either majority-reference class has fewer than five observed cases, skip the finding's simulation and report the reason.

Define z_l = w*g1(l)+(1-w)*g2(l). Set a prevalence proxy pi0 to the empirical mean of (g1+g2)/2. This is the scenario anchor. Scenario pi is pi0 times the specified multiplier, bounded to [0.02,0.98]; record all values and any bounding. Let q_l = logistic(alpha + beta*(z_l-0.5)), with alpha uniquely chosen so sum(p_l*q_l)=pi. Generate latent truth Y|l ~ Bernoulli(q_l). Primary w=0.5 treats the two groups symmetrically in the truth mechanism, beta=4; sensitivities vary w, beta and pi.

To give models exactly specified **full-population** true AUCs while making their errors share group style, form randomized conditional probability-integral transforms of each group's positive fraction given Y. For group g, its finite conditional distribution is derived exactly from p_l*q_l or p_l*(1-q_l). For its observed group fraction v, sample U uniformly between F_g(v-|Y) and F_g(v|Y), then Z_g=Phi^-1(U). Z_g is standard normal within each truth class and increases with that group's tendency to call the study positive. Independent uniforms are used for the two groups. Numerical endpoint clipping at 1e-12 only prevents infinite normal quantiles.

Model scores are S_A = sqrt(2)*Phi^-1(AUC_A)*Y + sqrt(lambda)*Z_G1 + sqrt(1-lambda)*epsilon_A, and analogously S_B with Z_G2; epsilon terms are independent standard normals. Thus each marginal score is binormal with the specified full-population true AUC. Lambda specifies the scenario’s group-style inheritance variance fraction. A swap sensitivity exchanges which model inherits which group while keeping target AUCs unchanged. The generator implies scenario-specific conditional correlations and source sensitivities.

This construction adds hypothetical truth and scores to the observed label patterns. Varying those assumptions quantifies how model selection responds to each scenario.

## 6. Scenarios, estimands and Monte Carlo precision

[SIMULATION_SCENARIOS.md](SIMULATION_SCENARIOS.md) fixes all 13 cells per finding. Primary cells: AUC_A/AUC_B = .85/.85, .86/.85, .85/.86; inheritance lambda=.5, w=.5, beta=4, pi multiplier=1. Sensitivities at equal true AUC vary lambda=0/.25/.75, swap inheritance, w=.25/.75, beta=2/8, and pi multiplier=.5/1.5. Use 2,000 attempted replicates per primary cell and 1,000 per sensitivity cell, seed 20261029042 plus fixed finding/scenario offsets. Same synthetic sample and model scores feed all evaluation rules within each replicate.

Report AUC_A, AUC_B and their difference. Distinguish:

1. **Label-reference bias on the evaluated population:** mean(AUC against consensus - AUC against simulated Y) on the exact same cases, plus paired MCSE. This isolates reference-label distortion from the change in case mix.
2. **Population/selection effect:** mean truth-AUC on retained cases minus the specified full-population true AUC. Also report total consensus-AUC minus the full-population target. Their sum checks the decomposition.
3. **Model selection:** pick the larger reference AUC, with numerical ties at absolute difference <=1e-12 reported separately. For unequal full-population AUCs, misselection means choosing the lower-full-population-AUC model; disclose that filtering may change the retained-population true ordering. Additionally report disagreement with the simulated-Y AUC ordering on the same realized test sample, which is a different finite-sample endpoint. For equal true AUC, report P(select A), P(select B), ties and preference P(A)-P(B).
4. **Paired method contrast:** filtering minus full direct-majority changes in label bias, global-target misselection/preference, and oracle-ranking disagreement, restricted to replicates valid for both; show paired denominators and MCSEs. These contrasts combine changes in case mix and sample size. Common-retained-sample method contrasts must be identically zero.

Report conditional-on-valid estimates, attempted/valid counts and failure rates; selection probabilities also have all-attempt denominators with failures separate. Probability MCSE is sqrt(p*(1-p)/R_valid); paired contrasts use SD of replicate differences/sqrt(R_paired); means use SD/sqrt(R_valid). Replicate counts are fixed by scenario. MCSE measures simulation precision. The primary summaries are per finding, and any overall summary weights the findings equally.

## 7. Software and output

Use R 4.5.1 and the locked dependencies. The scripts write to the v1.4 subdirectories and verify plan and source hashes. Tests cover documented and unrecognized codes, latent-model eligibility, reconstruction of original patterns, voting identity across all 32 patterns, probability-integral transform normalization, binormal AUC recovery, equal-AUC symmetry with zero inheritance, and decomposition and common-sample identities.

Run the primary cells first, followed by the sensitivity cells in scenario-table order. The [run instructions](RUN.md) describe the aggregate data and figures. The [analysis supplement](REVIEW.md) presents the paired changes, simulation results and per-finding coverage.
