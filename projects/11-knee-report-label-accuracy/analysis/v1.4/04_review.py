"""Build the v1.4 analysis supplement and per-finding summary from aggregate tables."""
from pathlib import Path
import csv,json

here=Path(__file__).resolve().parent
project=here.parent.parent
results=project/'results/v1.4'
def rows(name):
    with (results/name).open() as f:return list(csv.DictReader(f))
def num(row,key):return float(row[key]) if row[key] else float('nan')
def pct(v):return f'{100*v:.1f}%'
def pp(v):return f'{100*v:+.1f}'
def mdtable(headers,data):
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(map(str,r))+' |' for r in data])
alignment=rows('alignment-paired-changes.csv')
ag=[r for r in alignment if r['metric']=='agreement']
kap={r['finding']:r for r in alignment if r['metric']=='kappa'}
cohort={r['finding']:r for r in rows('simulation-cohort.csv')}
sim=rows('simulation-summary.csv')
lookup={(r['finding'],r['scenario'],r['method']):r for r in sim}
paired={(r['finding'],r['scenario']):r for r in rows('simulation-paired-contrasts.csv')}
run=json.loads((results/'simulation-run.json').read_text())
dgm=rows('simulation-dgm.csv')
assert run['completed_cells']==len(dgm), (run['completed_cells'], len(dgm))
assert run['attempted_replicates']==sum(int(r['attempted']) for r in dgm), \
       (run['attempted_replicates'], sum(int(r['attempted']) for r in dgm))
advice={
 'ACL':'Use the documented any-affirmed map for report-label work; reserve clinical validation for an independent reference.',
 'MCL':'Resolve mild/grade-1 inclusion before pooling; the original apparent disagreement largely disappears for this pair.',
 'Medial Meniscus':'Specify what counts as an affirmed abnormality; adjudicate residual disagreements before interpreting accuracy.',
 'Lateral Meniscus':'Specify what counts as an affirmed abnormality; adjudicate residual disagreements before interpreting accuracy.',
 'Medial OA':'Include mild OA only if it matches the study target; do not infer an image-based grade from report agreement.',
 'Lateral OA':'Include mild OA only if it matches the study target; do not infer an image-based grade from report agreement.',
 'PF OA':'Declare the severity threshold before model evaluation; the shared report target differs from clinical grading.',
 'Effusion':'Make trace/mild effusion inclusion explicit; this definition change explains most pairwise disagreement.',
 'Synovitis':'Define mild inclusion and address missingness; only 599 studies support this paired comparison.',
 "Baker's":'Use an explicit presence target and quantify missingness; known pairs cover only about half the cohort.',
 'Contusion':'Prioritize review of residual discordance: about 9% remains even after the documented mapping.',
 'Fracture':'High agreement holds on a selected 1,485-study subset; preserve unknowns and validate independently.'}
practical=[]
for r in ag:
    f=r['finding'];c=cohort[f]
    practical.append(dict(finding=f,paired_n=r['common_n'],paired_cohort_fraction=int(r['common_n'])/4349,
       before_agreement=r['before'],after_agreement=r['after'],after_kappa=kap[f]['after'],
       simulation_complete_n=c['complete_n'],filter_retained_n=c['observed_retained_n'],
       retained_fraction_of_complete=c['retained_fraction'],retained_fraction_of_original=int(c['observed_retained_n'])/4349,
       recommendation=advice[f]))
with (results/'practical-evidence-table.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(practical[0]));w.writeheader();w.writerows(practical)

mapping_table=mdtable(['Source','Any affirmed abnormality','Moderate or greater','Permitted use'],[
 ['Pilkwang','YES=1; NO=0; UNK=missing','Not documented','Primary paired agreement'],
 ['Yunus','0.25/0.55/0.90–1=1; 0=0','0.55/0.90–1=1; 0/0.25=0','Both report targets; 0.05/0.50/undocumented=missing'],
 ['Steven full/v1','Positive definition not documented','Not documented','Original operational sensitivity/context only'],
 ['Dread','Not documented sufficiently','Not documented','Original operational sensitivity/context only'],
 ['Lixin','Description empty','Not documented','Original operational sensitivity/context only']])
align_table=mdtable(['Finding','Same paired n','Before','After','Change, pp (95% bootstrap interval)','Kappa before → after'],[
 [r['finding'],r['common_n'],pct(num(r,'before')),pct(num(r,'after')),
  f"{pp(num(r,'change'))} ({pp(num(r,'change_lower'))}, {pp(num(r,'change_upper'))})",
  f"{num(kap[r['finding']],'before'):.3f} → {num(kap[r['finding']],'after'):.3f}"] for r in ag])
equal_table=[];unequal_table=[];bias_table=[]
for f,c in cohort.items():
    d=lookup[f,'equal_true_auc','full_direct'];k=lookup[f,'equal_true_auc','retained_both_agree']
    equal_table.append([f,c['complete_n'],f"{c['observed_retained_n']} ({pct(num(c,'retained_fraction'))})",
      pct(num(d,'p_select_A_estimate')),pct(num(k,'p_select_A_estimate')),
      f"{num(d,'reference_delta_estimate'):+.3f}",f"{num(k,'reference_delta_estimate'):+.3f}",f"{num(k,'truth_delta_estimate'):+.3f}"])
    vals=[]
    for sc in ['A_better','B_better']:
        for method in ['full_direct','retained_both_agree']:
            z=lookup[f,sc,method];vals.append(pct(num(z,'misselection_global_estimate')))
    unequal_table.append([f]+vals)
    bias_table.append([f]+[f"{num(z,'label_bias_'+m+'_estimate'):+.3f}" for z in [d,k] for m in ['A','B']])
equal_table=mdtable(['Finding','Complete n','Observed retained n (%)','P(A), full','P(A), retained','Ref ΔAUC, full','Ref ΔAUC, retained','Truth ΔAUC, retained'],equal_table)
unequal_table=mdtable(['Finding','A better: full error','A better: retained error','B better: full error','B better: retained error'],unequal_table)
bias_table=mdtable(['Finding','Full bias A','Full bias B','Retained bias A','Retained bias B'],bias_table)
sensitivity=[]
for scenario in ['no_inheritance','weak_inheritance','strong_inheritance','swap_training_groups','truth_favors_group1','truth_favors_group2','weak_truth_alignment','strong_truth_alignment','lower_prevalence','higher_prevalence']:
    ds=[r for r in sim if r['scenario']==scenario and r['method']=='full_direct'];ks=[r for r in sim if r['scenario']==scenario and r['method']=='retained_both_agree']
    def span(rs):return f"{pct(min(num(r,'p_select_A_estimate') for r in rs))}–{pct(max(num(r,'p_select_A_estimate') for r in rs))}"
    sensitivity.append([scenario,span(ds),span(ks),str(sum(num(r,'p_select_A_estimate')>.5 for r in ds)),str(sum(num(r,'p_select_A_estimate')>.5 for r in ks))])
sens_table=mdtable(['Equal-AUC sensitivity','P(A) range, full','P(A) range, retained','Findings P(A)>50%, full /12','Retained /12'],sensitivity)
practical_table=mdtable(['Finding','After alignment','Paired coverage of 4,349','Practical next step'],[
 [r['finding'],pct(float(r['after_agreement'])),pct(r['paired_cohort_fraction']),r['recommendation']] for r in practical])
review=f'''# v1.4 exploratory analysis: definition alignment and consensus-reference model selection

**Exploratory analysis supplement, 2026-10-29.**

The v1.4 plan was finalized locally before execution and published in full afterward. [Publication record](FREEZE_DEVIATION.md)

Five public report-label sources share 4,349 studies. Applying the same definition to two sources substantially increases agreement on the same studies. In simulations based on the five sources’ original labels, majority-vote evaluation can favor a model that shares the labeling style of one source group.

## 1. Report-label definitions

The mappings use the publishers’ label definitions. [Definition mapping](DEFINITION_MAPPING.md) · [120-row map](definition-map.csv) · [Source documentation](source-documents.csv) · [Exploratory plan](SAP-v1.4.md)

{mapping_table}

For each of the twelve findings, Pilkwang and Yunus support paired agreement for any affirmed abnormality. Yunus also supports a moderate-or-greater positive fraction. The five-source simulation uses the original operational codes.

The any-affirmed target includes mild/trace findings, excludes explicit denials, and retains unmentioned/uncertain as missing. Three Yunus entries have undocumented numeric codes (one 0.40 and two 0.75) and are treated as missing. Yunus’s moderate-or-greater positive fraction is identical under both codings on the fixed known samples.

## 2. Observed changes on identical before/after samples

{align_table}

All change estimates have 2,000 valid joint study-bootstrap draws. Pilkwang's verdict coding is unchanged. The principal change is that Yunus's documented mild code 0.25 becomes positive. For effusion, disagreement falls from 39.8% to 0.5%; for synovitis from 31.6% to 1.3%. Contusion retains the largest residual disagreement, about 9%. [Study limitations](../../report.md#limitations)

![Paired definition alignment](../../figures/v1.4/definition-alignment.png)

Full positive-fraction changes and known/excluded counts are in [paired changes](../../results/v1.4/alignment-paired-changes.csv) and [denominators](../../results/v1.4/alignment-denominators.csv). The [five-source context table](../../results/v1.4/nonharmonized-five-source-context.csv) applies the documented mapping to Pilkwang and Yunus.

## 3. Simulation scenarios

G1 = Steven/Pilkwang/Lixin; G2 = Dread/Yunus. Model A inherits G1’s label style and model B inherits G2’s, except in the swap scenario. The generator preserves each finding’s original five-source complete-case joint label-pattern distribution in expectation. The scenario assumptions specify truth and score-error relationships, and the score construction sets each model’s full-population true AUC exactly.

The three primary scenarios are A/B true AUC = **0.85/0.85**, **0.86/0.85**, and **0.85/0.86**, with inheritance variance 0.5, equal group weight in the truth mechanism, truth slope 4, and prevalence multiplier 1. Each has 2,000 replicates per finding. Ten sensitivity scenarios (1,000 replicates each) vary inheritance, swap the inherited group, and vary the assumed truth mechanism/prevalence. See [all 13 scenario rows](SIMULATION_SCENARIOS.md) and [exact generator](SAP-v1.4.md#5-empirically-constrained-simulation-generator).

Calibration uses the original complete-label subset, with 573–3,987 studies per finding from the 4,349-study cohort. The prevalence anchor is a simulation input. The groups came from clustering the original codes, so differences in how sources define a positive label may contribute to the clusters.

## 4. Equal underlying quality: which model gets selected?

Both full-population true AUCs are 0.85. P(A) measures selection preference. Ref ΔAUC is A minus B against the reference; truth ΔAUC is against simulated truth on the same retained cases. Retained n in the table is the observed calibration count; simulated mean n and MCSE are separately reported in [DGM summaries](../../results/v1.4/simulation-dgm.csv).

{equal_table}

Direct majority favors the model that learned the Steven/Pilkwang/Lixin labelling style in **10 of 12 findings**, but favors B for both menisci. Under the primary effusion scenario, A is selected in all 2,000 direct-majority replicates despite equal true AUC; after retaining only group-agreement cases, A is selected 8.4% of the time. These frequencies are conditional on the simulation assumptions.

Filtering retains 58.7%–91.8% of the complete-label subset, hence abstains on 8.2%–41.3%. For effusion it retains 2,262 of 3,856 complete cases; for synovitis 354 of 573, only 8.1% of the original 4,349 studies. G2 ties and between-group disagreement are reported separately in [cohort calibration](../../results/v1.4/simulation-cohort.csv).

![Equal true AUC selection](../../figures/v1.4/equal-auc-selection.png)

**Common-sample result:** on retained cases the five-source majority label and group-agreement label are identical. Their AUCs and chosen models are therefore identical. Exhaustive checks over all 32 patterns and per-draw checks found zero violations. The full and retained results therefore differ through case mix and sample size.

## 5. AUC distortion and filtering's selection effect

The following is mean(reference AUC − synthetic-truth AUC) on identical evaluated cases, in the equal-true-AUC scenario. It isolates label-reference distortion from population selection. Exact MCSEs and valid denominators are in [the complete summary](../../results/v1.4/simulation-summary.csv).

{bias_table}

For example, effusion's full-sample reference AUC is biased by about +0.050 for A and −0.099 for B. Filtering reduces the difference to about +0.030/+0.031 label-reference bias and changes the conditional true AUCs. The output tables report `selection_effect = truth AUC on evaluated cases − full-population target` and `total_bias = label_bias + selection_effect`; this decomposition was checked per replicate.

![AUC label-reference bias](../../figures/v1.4/auc-label-bias.png)

## 6. When one model has higher true AUC in the simulated full population

Error here means choosing the lower **full-population** true-AUC model. The retained subset can have a different true ordering, so this is distinct from disagreement with the synthetic-truth ranking on the same realized test sample. Both endpoints, ties, failures and paired contrasts are supplied.

{unequal_table}

For effusion, when B's true AUC is 0.86 versus A's 0.85, error falls from 100.0% to 3.8%; when A is better by the same amount, error rises from 0.0% to 80.5%. Some of this reversal reflects a different conditional true ordering after selection. The contrasts pair methods within each replicate. [Paired MCSEs and denominators](../../results/v1.4/simulation-paired-contrasts.csv)

![Unequal AUC misselection](../../figures/v1.4/unequal-auc-misselection.png)

## 7. Sensitivity analysis and precision

{sens_table}

The ranges span twelve findings. With zero inheritance, P(A) stays near 50% (47.1%–51.7% full and 46.9%–51.5% retained). Swapping model-group inheritance reverses the broad direction. Changes in the truth assumptions affect magnitudes and sometimes directions.

All **156 cells and 192,000 attempted replicates** completed with valid reference and synthetic-truth AUCs. Ranking ties are counted separately. The maximum probability MCSE is about 1.12 percentage points for 2,000-draw scenarios and 1.58 points for 1,000-draw scenarios. [Run record](../../results/v1.4/simulation-run.json) · [Software checks](../../results/v1.4/software-checks.csv)

## 8. Agreement, coverage and next steps by finding

{practical_table}

The CSV also includes complete-case and retained-cohort coverage. [Download per-finding results](../../results/v1.4/practical-evidence-table.csv)

## Reproduction

The alignment scripts check source hashes and reproduce the original agreement estimates and complete binary-pattern counts. [Run instructions and output definitions](RUN.md)
'''
(here/'REVIEW.md').write_text(review)
print('Wrote the v1.4 analysis supplement and per-finding summary.')
