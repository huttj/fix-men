# Density Test: Does Formed-Male Density Buffer Boys' Outcomes Against Economic Shocks?

*Modeling stage for `01-system-map.md` prediction 5, scoped by `02-density-test-scoping.md`, data assembled in `DATA-INVENTORY.md`. This document reports the regression results. Scripts: `prepare_data.py` (data assembly) and `run_models.py` (all models). Full coefficient dump: `data/built/all_model_results.csv`. Raw console output: `data/built/run_models_output.txt`.*

## 5-line summary

The pre-registered primary test — does 1990 two-parent household density buffer the boy-girl income-rank and incarceration gap against the ADH China-trade shock — comes back **null across all four primary cells** (all interaction p-values between 0.13 and 0.35). Where the point estimate leans one way, it mostly leans **opposite** the resilience-buffer prediction (higher single-parent share associated with *less*, not more, shock damage to boys), though never significantly so in the primary set. Robustness checks are almost entirely consistent with this null, with one exception worth flagging honestly: excluding the South makes the anti-hypothesis sign statistically significant on three of four cells. Levels-only models show whatever pattern exists in income rank hits boys and girls almost equally (a shared area effect, not boys-specific), while incarceration shows a larger (but still non-significant) male coefficient. **This is a real result that weakens the scaffolding-buffer version of prediction 5** — Chetty's original main effect (single-parent share correlates with worse boy-girl gaps) replicates in our data, but the novel piece — that density *buffers against a shock* — does not show up.

## 1. The question

Do commuting zones (CZs) with higher formed-male density — proxied here by two-parent household share, following the scoping doc's recommended scope-down — show smaller boy-girl outcome damage from equal-sized economic shocks (ADH Chinese import-competition exposure)? This tests the **interaction** between density and shock, which is the novel quantity: Chetty's team already established (2016) that boy-girl gaps vary by geography and covary with single-parent share in a static cross-section. What hasn't been tested is whether that density measure **buffers against a shock**, which is what "resilience" in prediction 5 actually claims.

## 2. Data

| Source | Role | Key columns used |
|---|---|---|
| Opportunity Insights `cz_outcomes_simple.csv` (741 CZs) | Outcomes | `kfr_pooled_male_p25`, `kfr_pooled_female_p25`, `jail_pooled_male_p25`, `jail_pooled_female_p25`, `pooled_pooled_count` (population weight) |
| Opportunity Insights `cz_covariates.csv` (741 CZs, "Table 11") | Predictor + controls | `singleparent_share1990`, `singleparent_share2000`, `med_hhinc1990`, `share_black2000`, `frac_coll_plus2000`, `popdensity2000` |
| ADH `workfile_china.dta` (722 CZs x 2 periods) | Shock | `d_tradeusch_pw` (renamed `shock_9000` for the 1990-2000 change, `shock_0007` for the 2000-2007 change), `l_shind_manuf_cbp` (1990 manufacturing share, renamed `manuf_share_1990`), `statefip` (clustering), region dummies (South flag) |
| ADH `cw_cty_czone.dta` | Crosswalk | `czone` <-> `cty_fips`, used for the county-level replication |
| ACS `B09002` county pull (`acs_b09002_county.csv`) | Robustness-only predictor | `two_parent_share` at county grain, 2020-2024 vintage |

**Analysis unit and coverage**: CZ is the primary unit (741 Chetty CZs, merging cleanly to 722 that also appear in ADH's shock file — the ADH sample excludes Alaska, Hawaii, and a few very small non-continental CZs, a known and expected ~2.6% coverage loss, not a data problem). County is the replication unit (3,219 Chetty counties, dropping to ~3,070-3,078 after requiring a CZ match, an ADH-shock match, and (for the ACS-vintage spec) a non-missing ACS pull).

**Boy-girl gap outcomes** (male minus female): `kfr_gap = kfr_pooled_male_p25 - kfr_pooled_female_p25` (mean **-0.019** at CZ level — boys underperform girls on average, consistent with the literature) and `jail_gap = jail_pooled_male_p25 - jail_pooled_female_p25` (mean **+0.036** — boys are incarcerated more than girls, as expected).

## 3. Specification

**Primary model** (run separately for each of the 2 outcomes x 2 shock periods = 4 primary cells):

```
outcome_gap = b0 + b1*singleparent_share1990 + b2*shock_period + b3*(singleparent_share1990 x shock_period)
              + controls + e
```

- Unit: CZ. Weights: population-weighted, using `pooled_pooled_count` (the number of children underlying the pooled outcome cell — the natural population weight for this outcome file). SEs: clustered by state (`statefip`, taken from ADH's CZ-level assignment, which is constant within CZ across both shock periods — verified).
- Predictor: `singleparent_share1990` (predates the shock, per the task's instruction, so the density measure isn't itself responding to the shock).
- Shock: `d_tradeusch_pw`, ADH's pre-built CZ-level shift-share import-exposure instrument, run **separately** for the 1990-2000 period (`shock_9000`) and the 2000-2007 period (`shock_0007`), not stacked. **Why not stacked**: the outcome (Opportunity Atlas kfr/jail, measured on a cohort born ~1978-83, decades after either shock period) does not itself vary by period — it is a single cross-sectional measure per CZ. Stacking a non-varying Y against two different shock columns would duplicate Y rather than add independent information and would need CZ-clustering (not just state-clustering) to avoid mechanically deflated SEs. Running the two periods as separate cross-sections, which the task explicitly allows ("stack or run separately as ADH do"), is the cleaner and more honest choice given this.
- Controls, all measured at or before 2000 to avoid conditioning on shock-affected values: `med_hhinc1990` (area income), `share_black2000` (racial composition — 2000 is the earliest vintage in this file), `frac_coll_plus2000` (education), `popdensity2000` (density/urbanicity), `manuf_share_1990` (1990 manufacturing employment share — included because manufacturing composition mechanically predicts shock exposure size; omitting it would leave the shock confounded with pre-existing industrial character).

**Timing caveat, stated up front**: the outcome cohort (born ~1978-83) was aged roughly 7-22 during the 1990-2000 shock window (mostly still school-age/childhood) but roughly 17-29 during the 2000-2007 window (many already adults). The 1990-2000 period is the cleaner test of "shock during childhood"; the 2000-2007 period is included per the task's specification but some of its exposure falls after the relevant childhood window for a meaningful share of the cohort. This is flagged, not hidden.

## 4. Primary results (all 4 pre-registered cells reported)

**Outcome: `kfr_gap` (income-rank gap, male minus female), CZ level, population-weighted, SE clustered by state**

| | 1990-2000 shock | 2000-2007 shock |
|---|---|---|
| singleparent_share1990 | -0.0788 (0.0354), p=0.026 | -0.0802 (0.0368), p=0.030 |
| shock | -0.0026 (0.0019), p=0.181 | -0.0017 (0.0015), p=0.238 |
| **interaction (singleparent_share1990 x shock)** | **+0.0117 (0.0091), p=0.201** | **+0.0066 (0.0071), p=0.353** |
| N | 722 | 722 |
| R² | 0.540 | 0.542 |

**Outcome: `jail_gap` (incarceration gap, male minus female), CZ level, population-weighted, SE clustered by state**

| | 1990-2000 shock | 2000-2007 shock |
|---|---|---|
| singleparent_share1990 | -0.1024 (0.0745), p=0.169 | -0.0758 (0.0696), p=0.276 |
| shock | +0.0015 (0.0022), p=0.492 | +0.0024 (0.0023), p=0.302 |
| **interaction (singleparent_share1990 x shock)** | **-0.0193 (0.0126), p=0.127** | **-0.0188 (0.0122), p=0.123** |
| N | 720 | 720 |
| R² | 0.480 | 0.490 |

(Full control coefficients — `med_hhinc1990`, `share_black2000`, `frac_coll_plus2000`, `popdensity2000`, `manuf_share_1990` — are in `data/built/run_models_output.txt` and `data/built/all_model_results.csv`.)

**Reading the signs against the hypothesis**: prediction 5 says higher formed-male density (= *lower* single-parent share) buffers boys against shock damage. Under that hypothesis, `kfr_gap` (already negative on average) should get *more negative* as shock hits *high*-single-parent-share areas — i.e., the predicted interaction sign is **negative**. We got **positive** in both periods (not significant). For `jail_gap` (already positive on average, more male incarceration), the hypothesis predicts the gap should widen further (more positive) in high-single-parent-share areas hit by shock — i.e., a predicted **positive** interaction. We got **negative** in both periods (not significant).

**Bottom line on the primary set**: all four interaction terms are statistically indistinguishable from zero (p between 0.12 and 0.35), and where there's a directional lean at all, it points the opposite way from the resilience-buffer prediction, not the same way. This is a clean, non-cherry-picked null: **prediction 5's shock-interaction claim does not show up in the primary specification.**

Two things worth noting as sanity checks on the modeling pipeline itself, not on the hypothesis:
- The **main effect** of `singleparent_share1990` on `kfr_gap` **does replicate Chetty's direction** (negative, i.e. higher single-parent share -> worse relative outcomes for boys), and is statistically significant (p=0.026, p=0.030) — this is reassuring: the pipeline recovers a known, previously-established result, which increases confidence that the null on the *interaction* (the actually novel test) is a real null and not a broken setup.
- The main effect on `jail_gap` is **not** significant here (p=0.17, p=0.28) even though the DATA-INVENTORY's raw bivariate check found a strong positive correlation (r=+0.50). Adding controls — especially `share_black2000`, which is large and highly significant (b≈0.125, p<0.001) in every jail_gap spec — absorbs most of what the uncontrolled correlation was picking up. This is disclosed as a genuine feature of the controlled model, not suppressed.

## 5. Robustness checks

All robustness cells are reported below in full — none were selected after looking at results.

### 5a. Unweighted (same spec, no population weight)

| Outcome x period | b (interaction) | SE | p | N |
|---|---|---|---|---|
| kfr_gap x 1990-2000 | +0.0138 | 0.0089 | 0.119 | 722 |
| kfr_gap x 2000-2007 | -0.0008 | 0.0070 | 0.912 | 722 |
| jail_gap x 1990-2000 | **-0.0120** | 0.0056 | **0.033** | 720 |
| jail_gap x 2000-2007 | -0.0075 | 0.0055 | 0.167 | 720 |

One cell (jail_gap, 1990-2000, unweighted) crosses conventional significance — still in the anti-hypothesis (negative) direction, not the predicted one.

### 5b. County-level replication

Two variants, since the county file has no native 1990-vintage two-parent-share measure:

**(i) ACS 2020-2024 vintage** (`singleparent_share_acs`) — a genuinely different, more recent measure, not the same-vintage predictor. Flagged limitation: this is a *post-shock* vintage, so it cannot cleanly predate the shock the way the CZ-level 1990 measure does.

| Outcome x period | b (interaction) | SE | p | N |
|---|---|---|---|---|
| kfr_gap x 1990-2000 | +0.0031 | 0.0044 | 0.490 | 3,078 |
| kfr_gap x 2000-2007 | +0.0029 | 0.0027 | 0.286 | 3,078 |
| jail_gap x 1990-2000 | -0.0095 | 0.0058 | 0.099 | 3,070 |
| jail_gap x 2000-2007 | -0.0070 | 0.0038 | 0.063 | 3,070 |

**(ii) CZ's 1990 share broadcast to member counties** (same vintage as primary, but every county in a CZ gets an identical value — not a true county-grain measure, just a finer-grained outcome test using the correct-vintage predictor):

| Outcome x period | b (interaction) | SE | p | N |
|---|---|---|---|---|
| kfr_gap x 1990-2000 | +0.0082 | 0.0141 | 0.559 | 3,078 |
| kfr_gap x 2000-2007 | +0.0025 | 0.0114 | 0.824 | 3,078 |
| jail_gap x 1990-2000 | +0.0102 | 0.0201 | 0.612 | 3,070 |
| jail_gap x 2000-2007 | +0.0126 | 0.0157 | 0.425 | 3,070 |

Neither county-level variant is significant anywhere; note the jail_gap sign is unstable across the two county variants (negative with ACS vintage, positive with CZ-broadcast vintage) — a sign that these county-level estimates are noisy and shouldn't be over-read either way.

### 5c. 2000 single-parent vintage (CZ level, otherwise identical to primary)

| Outcome x period | b (interaction) | SE | p | N |
|---|---|---|---|---|
| kfr_gap x 1990-2000 | +0.0098 | 0.0087 | 0.258 | 722 |
| kfr_gap x 2000-2007 | +0.0065 | 0.0063 | 0.297 | 722 |
| jail_gap x 1990-2000 | -0.0167 | 0.0107 | 0.117 | 720 |
| jail_gap x 2000-2007 | -0.0165 | 0.0095 | 0.082 | 720 |

Same signs, same non-significance pattern as the 1990-vintage primary spec — the choice of single-parent-share vintage is not driving the null.

### 5d. Excluding the South (Census South Atlantic + East South Central + West South Central divisions; 432 of 722 CZs remain)

| Outcome x period | b (interaction) | SE | p | N |
|---|---|---|---|---|
| kfr_gap x 1990-2000 | **+0.0291** | 0.0124 | **0.019** | 432 |
| kfr_gap x 2000-2007 | -0.0025 | 0.0134 | 0.853 | 432 |
| jail_gap x 1990-2000 | **-0.0472** | 0.0147 | **0.001** | 431 |
| jail_gap x 2000-2007 | **-0.0496** | 0.0164 | **0.002** | 431 |

**This is the one place the null breaks, and it breaks in the anti-hypothesis direction, not the pro-hypothesis one.** Excluding the South, three of four cells become significant, and every significant coefficient has the sign opposite the resilience-buffer prediction (kfr_gap interaction should be negative under the hypothesis but is *positive* here; jail_gap interaction should be positive but is *negative*, and strongly so). Read plainly: outside the South, CZs with a *higher* single-parent share appear to see *less* boy-girl-gap damage from the shock, not more. This is an exploratory (non-pre-registered) subsample cut, so it should not be treated as a confirmed finding on its own — but it is reported in full because the task requires reporting all cells, and because a null that flips to a significant *opposite*-signed result under a plausible robustness cut is more informative than a null that stays quietly null everywhere.

### 5e. Boys' and girls' outcome levels separately (not just the gap)

This checks whether any density x shock pattern is boys-specific or a shared area effect that gap-differencing would net out regardless.

| Outcome (level) x period | b (interaction) | SE | p | N |
|---|---|---|---|---|
| kfr, boys x 1990-2000 | +0.0535 | 0.0299 | 0.074 | 722 |
| kfr, boys x 2000-2007 | +0.0501 | 0.0231 | 0.030 | 722 |
| kfr, girls x 1990-2000 | +0.0418 | 0.0245 | 0.088 | 722 |
| kfr, girls x 2000-2007 | +0.0435 | 0.0207 | 0.035 | 722 |
| jail, boys x 1990-2000 | -0.0219 | 0.0142 | 0.122 | 722 |
| jail, boys x 2000-2007 | -0.0213 | 0.0135 | 0.114 | 722 |
| jail, girls x 1990-2000 | -0.0026 | 0.0020 | 0.187 | 720 |
| jail, girls x 2000-2007 | -0.0026 | 0.0017 | 0.143 | 720 |

**Income rank**: the boys' and girls' level coefficients are close in size (0.050-0.054 for boys vs. 0.042-0.044 for girls) and both marginally significant in the 2000-2007 period — consistent with a **shared area effect** (something about lower-single-parent-share areas responding differently to the shock helps both sexes' income rank by a similar amount), not a boys-specific mechanism. This matters directly for interpretation: since boys and girls move together here, the near-zero `kfr_gap` interaction in the primary spec isn't masking a boys-specific effect — there mostly isn't one to mask.

**Incarceration**: the boys' level coefficient (-0.021 to -0.022) is about 8x the size of the girls' level coefficient (-0.0026), suggesting whatever small, non-significant pattern exists in incarceration is more concentrated in boys than in the shared-effect income-rank case. But neither the boys' level coefficient nor the `jail_gap` coefficient it feeds into reaches significance in the primary spec, so this reads as a suggestive asymmetry, not a finding.

## 6. Honesty and limitations (non-negotiable per task instructions)

- **This is an ecological association, not a causal estimate.** No individual-level mechanism is tested or implied. CZs are not randomly assigned either their single-parent share or their shock exposure.
- **The boy-girl gap design nets out shared area effects (school funding, general safety, cost of living) but not gendered ones.** A null or even a sign-flipped interaction here does not tell us that formed-male density has *no* gendered channel of influence — only that this specific ecological signature of a buffering channel doesn't show up in this data at this level of aggregation. Confounds that hit boys and girls differently (e.g., area-level marriage-market conditions, gendered labor-market composition) are not netted out by the gap and are not separately identified here.
- **Reverse causality / selection on both sides remains live.** Areas are not randomly assigned their manufacturing exposure (ADH's own reason for treating the shift-share as an instrument rather than raw manufacturing decline in their causal framework) nor their family-structure composition; both may reflect deeper, unobserved regional history. Note also that this analysis uses ADH's `d_tradeusch_pw` in reduced form (as a shock regressor), not instrumented by `d_tradeotch_pw_lag` as ADH themselves do for their own labor-market outcomes — appropriate here because our outcome is a different (later, Chetty-cohort) outcome than ADH's own labor-market dependent variables, but it does mean this analysis inherits less of ADH's own identification strategy than a full replication would.
- **Timing mismatch**: as flagged in Section 3, the 2000-2007 shock period only partly precedes the relevant childhood window for the outcome cohort (born ~1978-83); results for that period should be weighted somewhat less than the 1990-2000 period on pure design grounds, independent of what the data show.
- **County-level two-parent share (ACS vintage) postdates the shock by 15-30 years**, a real limitation on that specific robustness leg, disclosed in Section 5b rather than treated as an equal-strength replication of the CZ-level primary result.
- **No p-hacking**: the primary set is exactly the 2 outcomes x 2 periods = 4 cells specified by the task before any model was run; every one of those 4 cells is reported above regardless of significance. Everything past Section 4 is explicitly labeled robustness or exploratory, including the South-exclusion cut that happens to be the only place a significant result appears.

## 7. What this does to prediction 5

**Verdict**: The pre-registered primary test of prediction 5's shock-resilience claim — that CZs with denser formed-male presence (proxied by 1990 two-parent household share) show smaller boy-girl outcome damage from equal-sized China-trade shocks — returns a **null result across all four primary cells** (income-rank gap and incarceration gap, both ADH shock periods; interaction p-values 0.12-0.35), and where the point estimates lean at all, they lean opposite the predicted direction rather than confirming it. This null survives most robustness checks (unweighted, 2000 single-parent vintage, county-level replication) essentially unchanged, with one notable exception: excluding the South turns three of four cells significant, and every one of those significant coefficients is sign-flipped against the hypothesis (higher single-parent share associated with *less* shock damage to boys outside the South, not more). The levels-only check further shows that whatever pattern exists in income rank moves boys and girls together, which is more consistent with a shared area-resilience effect than with a boys-specific buffering mechanism, while incarceration shows a larger but still non-significant boys-specific lean. Taken together, this is a genuine falsification signal for the scaffolding-buffer version of prediction 5 as specified: this ecological test, at this level of aggregation, with this shock and this density proxy, does not find that formed-male density buffers boys against economic-shock damage, and the one place a statistically real pattern emerges points toward the opposite of a buffering story. This does not kill the broader S1-depletion hypothesis in the systems map — it is one narrow, honestly-null (and partly sign-flipped) test of one operationalization of one of its five predictions, using a density proxy (two-parent share) rather than the untested non-father formed-male measures (male teachers, coaches) the original prediction also named — but it removes this specific "Chetty-style data can test this NOW" claim from the list of confirmed evidence and moves it to the list of tested-and-not-confirmed claims.
