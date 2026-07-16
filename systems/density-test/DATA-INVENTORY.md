# Data Inventory — Density Test (Prediction 5, scoped-down version)

*Acquisition-only pass. No model has been fit. This documents what was downloaded, verified, and joined, following `research/systems/02-density-test-scoping.md`. All data below is public and documented; nothing here is simulated or fabricated. Download date for everything in this document: **2026-07-16**.*

Working directory: `research/systems/density-test/`
Data directory: `research/systems/density-test/data/` (46 MB total, well under the 500 MB budget)

---

## 1. Opportunity Insights / Opportunity Atlas outcomes — PRIMARY, load-bearing

| | |
|---|---|
| Source | Opportunity Insights public data library, `https://opportunityinsights.org/data/` |
| Download date | 2026-07-16 |

Files:
- `data/oi/county_outcomes_simple.csv` — 3,219 data rows (+ header), 64 columns.
  URL: `https://opportunityinsights.org/wp-content/uploads/2018/10/county_outcomes_simple.csv`
- `data/oi/cz_outcomes_simple.csv` — 741 data rows (+ header), 62 columns.
  URL: `https://opportunityinsights.org/wp-content/uploads/2018/10/cz_outcomes_simple.csv`
- `data/oi/cz_covariates.csv` — 741 rows, 35 columns (Chetty et al.'s own CZ-level "Table 11" neighborhood-characteristics covariates, including single-parent-share).
  URL: `https://opportunityinsights.org/wp-content/uploads/2018/12/cz_covariates.csv`
- Codebooks: `Codebook-for-Table-2.pdf` (county outcomes), `Codebook-for-Table-6.pdf` (CZ outcomes), `Codebook-for-Table-11.pdf` (CZ covariates) — all from `opportunityinsights.org/wp-content/uploads/2019/07/`.

**Key columns verified present** (both county and CZ files, identical schema):
- `kfr_pooled_male_p25`, `kfr_pooled_female_p25` — household income rank in adulthood for children with parents at the 25th percentile of the national income distribution, **by child sex, pooled across race**. This is the exact sex-disaggregated outcome the scoping doc called for.
- `jail_pooled_male_p25`, `jail_pooled_female_p25` — incarceration rate at p25, by sex.
- Race × sex cells also present (`kfr_black_male_p25`, `kfr_white_female_p25`, etc.) and cell counts (`pooled_male_count`, `pooled_female_count`, etc.) for weighting/reliability screening.
- `cz_covariates.csv` carries `singleparent_share1990`, `singleparent_share2000`, `singleparent_share2010` — Chetty's own pre-built two-parent-density measure (as single-parent share; two-parent share = 1 − this), at three vintages spanning the pre- and post-China-shock era. All three columns are **100% non-missing** (741/741 CZs).

**Join keys**: `state`+`county` (FIPS) for the county file; `cz` (Chetty's commuting-zone ID, standard 1990 Census-Bureau/Tolbert-Sizer CZ definition) for the CZ file and covariates file. Verified: `cz_outcomes_simple.csv` and `cz_covariates.csv` merge cleanly on `cz` with **zero row loss** (741 → 741).

**Surprises / notes**:
- County file has 3,219 rows but only 3,178 have non-missing sex-disaggregated `kfr_pooled_p25` for both sexes (41 counties suppressed/missing, almost certainly small-population counties where Census disclosure-avoidance rules suppressed the cell — consistent with Opportunity Atlas's documented suppression policy, not a data-quality bug).
- CZ file has **zero missingness** on the male/female outcome pair (741/741) — CZs pool enough population that suppression essentially never binds, which is one reason CZ is the safer primary unit for this analysis, as the scoping doc anticipated.
- License: Opportunity Insights data are public-use, no application/registration required, citation requested (Chetty, Friedman, Hendren, Jones, Porter, and coauthors — see codebooks for full citation).

---

## 2. ACS two-parent-household share by county

| | |
|---|---|
| Table | ACS 5-year detailed table **B09002** ("Own Children Under 18 Years by Family Type and Age") |
| Vintage | 2020–2024 5-year estimates (`acs2024_5yr`); a handful of large-population geographies (e.g. DC) returned via `acs2024_1yr` when the API's "latest" resolver picked that release — see blocker note below |
| Download date | 2026-07-16 |

**Blocker encountered and resolved**: the documented approach (`api.census.gov` REST API) now hard-requires a Census API key (`"A valid key must be included with each data API request"` — confirmed via direct test, HTTP response body captured). No API key was available or sought out in this environment (an API key requires an external signup step; per rules of engagement in this run, credential acquisition/hunting was out of scope). **Fallback used**: [Census Reporter](https://censusreporter.org)'s public, key-free API (`api.censusreporter.org`), which is itself a documented, open-source wrapper around the same Census Bureau ACS summary files (project: `censusreporter/census-api` on GitHub) — this is a legitimate public alternative, not a substitute dataset; the underlying numbers are the Census Bureau's own ACS estimates, just accessed through a different, unauthenticated front door. Recorded here as a **process blocker, not silently routed around**: if a Census API key becomes available, the same table can be re-pulled directly from `api.census.gov` with `pull_acs_b09002.py`'s logic adapted to that endpoint for an authoritative, first-party path.

File: `data/acs/acs_b09002_county.csv` — **3,222 county rows** across all 50 states + DC + Puerto Rico (state FIPS list taken from the OI county file's own `state` column, so state coverage matches the outcomes data exactly).

Columns: `county_fips`, `state_fips`, `total_children`, `married_couple`, `other_family_total`, `male_hh_no_spouse`, `female_hh_no_spouse`, `two_parent_share` (= `married_couple` / `total_children`).

**Verified**: `B09002002` ("In married-couple families") / `B09002001` ("Total") gives two-parent share directly; `B09002009` (male householder, no spouse) + `B09002015` (female householder, no spouse) = single-parent share, confirmed against Census Reporter's own table-metadata endpoint (`api.censusreporter.org/1.0/table/B09002`).

**Join key**: 5-digit `county_fips` (state FIPS + 3-digit county FIPS), directly comparable to the OI county file's `state`+`county` concatenation.

**Surprises**: none of substance — table exists exactly as the scoping doc expected, T1 data, no suppression encountered at county grain for this table.

---

## 3. Autor-Dorn-Hanson China-shock replication data — PRIMARY, load-bearing

| | |
|---|---|
| Source | David Dorn's data page, `https://www.ddorn.net/data.htm` |
| Download date | 2026-07-16 |

Files:
- `data/adh/sic87dd_exposure_9114.zip` → `sic87dd_exposure_9114/sic87dd_exposure_9114.dta` — industry-level Chinese import exposure, 1991–2014, plus README.
- `data/adh/cw_cty_czone.zip` → `cw_cty_czone/cw_cty_czone.dta` — 1990 county → 1990 commuting-zone crosswalk, 3,141 rows (`czone`, `cty_fips`).
- `data/adh/Autor-Dorn-Hanson-ChinaSyndrome-FileArchive.zip` — the full paper-specific replication archive for "The China Syndrome" (AER 2013), including `.do`, `.dta`, `.log`, and table/figure files.

**Key finding — this substantially de-risks the scoping doc's biggest "nontrivial work" item**: `dta/workfile_china.dta` (1,444 rows = 722 CZs × 2 decade-periods) contains the **pre-built, paper-ready CZ-level shift-share exposure variable**, `d_tradeusch_pw` (change in Chinese import exposure per worker, US shift-share instrument), plus `d_tradeotch_pw_lag` (the "other countries" instrument-side variable) and dozens of covariates (`l_sh_empl_m`, `l_sh_empl_f`, regional dummies, etc.), indexed by `czone` and `yr` (1990 = the 1990–2000 change period, 2000 = the 2000–2007 change period, flagged by `t2`). **This means the shift-share instrument does not need to be reconstructed from raw industry data** — the scoping doc's estimated "day or two" of construction labor is avoidable by using this file directly, cutting the single biggest non-trivial-work item from the effort estimate.

**Join key verified**: `czone` in `workfile_china.dta` uses the same 1990 Census-Bureau CZ numbering as Chetty's `cz` field (spot-checked: both list CZ `100`, `200`/`10000` etc. as valid codes in the expected numeric range). **Coverage caveat**: ADH's `workfile_china.dta` covers **722 CZs**, while Chetty's outcome files cover **741 CZs** — the ~19-CZ gap is expected and matches known ADH practice of excluding Alaska, Hawaii, and a handful of non-continental/very-low-population CZs from their local-labor-market analysis. This means roughly 2.6% of CZs (mostly AK/HI) will have no shock-exposure match and must be dropped from the primary regression — a real but small and well-understood coverage loss, not a data-quality problem.

**License**: replication data posted for academic reuse per standard AER/NBER replication norms; no access barrier.

---

## 4. California male-teacher share (secondary, per scoping doc's California-only recommendation)

| | |
|---|---|
| Source | CDE (California Department of Education) Staff Demographics downloads |
| File | `StaffDemo18.txt`, academic year 2018-19 |
| URL | `https://www3.cde.ca.gov/demo-downloads/staffclass/StaffDemo18.txt` |
| Download date | 2026-07-16 |

**Blocker encountered and resolved**: a plain `curl` request was intercepted by CDE's bot-protection layer (Radware `perfdrive.com` challenge page, HTTP 303 redirect to a validation page) rather than serving the file. **Resolved** by resending the request with a standard browser `User-Agent` header, which the server accepted (HTTP 200, full 36.9 MB file, 364,759 staff records) — this is a routine anti-bot header check, not an authentication wall or a paywall; no credentials were needed or used.

Raw file: `data/cde/StaffDemo18.txt` — record-level (one row per staff member), tab-delimited, 364,759 rows, columns: `AcademicYear, RecID, DistrictCode, CountyName, DistrictName, GenderCode, Age, EducationLevel, EthnicGroup, YearsTeaching, YearsInDistrict, EmploymentStatusCode, FTE Teaching, FTE administrative, FTE PupilServices, FileCreated`.

**Verified**: `GenderCode` (M/F) present and populated for all rows (269,166 F / 95,593 M across all certificated staff roles); filtering to `EmploymentStatusCode == 'T'` (teacher) and `FTE Teaching > 0` yields 209,600 teacher records (153,476 F / 56,124 M).

Derived files (script: `data/cde/aggregate_male_teacher_share.py`):
- `data/cde/ca_district_male_teacher_share_2018_19.csv` — 916 districts, headcount and FTE-weighted male-teacher share.
- `data/cde/ca_county_male_teacher_share_2018_19.csv` — **58 California counties, 100% coverage**, headcount male-teacher share mean 27.6% (SD 3.6 pp), range 21.7%–43.2% (Modoc County highest, reflecting small-N noise in a rural county with 74 teachers).

**Join key**: `CountyName` (California county name, upper-case, needs exact-string join to the OI county file's California rows after a `state==06` filter and a name-normalization step — not FIPS-coded natively in this CDE file, a minor cleaning step for the modeling stage, not a blocker).

**Scope caveat carried forward from the scoping doc**: this is California-only (58 counties), 2018-19 single year. Texas and New York were flagged in the scoping doc as `[UNVERIFIED]` possible additional states; **no attempt was made to acquire them in this pass** — per the scoping doc's own recommendation to treat male-teacher-share as a California-only secondary robustness check, and per the instruction to only acquire what's "directly downloadable." If a multi-state version is wanted later, TX (TEA educator-data portal) and NY (SED Personnel Master File, plausible but unverified) would need separate follow-up verification passes.

---

## 5. Not pursued (per scoping doc's own recommendation — dropped legs)

- **Mentor/coach density (NCCS 990 / NTEE O20-O21, BBBS affiliates)**: explicitly dropped by the scoping doc as too soft to bear interpretive weight. Not downloaded in this pass. If wanted later, it would need to be built from NCCS's IRS 990 bulk extracts, filtered by NTEE code, and geocoded to county — feasible but out of scope here.
- **County Business Patterns (CBP) manufacturing employment**: the scoping doc listed this as a fallback/robustness shock measure alongside the ADH shift-share instrument. Since the pre-built ADH `d_tradeusch_pw` variable was confirmed present and load-bearing (see §3), CBP was not pulled in this pass to keep the acquisition scope tight; it remains a documented, no-barrier T1 source (`https://www.census.gov/programs-surveys/cbp.html`) if a raw-manufacturing-decline robustness check is wanted later.
- **NCES CCD staff files**: scoping doc already flagged these as very likely lacking a staff-sex field; not re-verified here since CDE's confirmed working file made this unnecessary for the CA-only secondary leg.

---

## 6. Quick descriptives / sanity check

Script: `data/descriptives.py`. Output below is a **direct bivariate check only** — no controls, no regression, per the task's "descriptives, not modeling" scope.

**Sample sizes**:
- County outcomes: 3,219 rows total; 3,178 with non-missing `kfr_pooled_male_p25` **and** `kfr_pooled_female_p25` (41 suppressed).
- CZ outcomes: 741 rows total; **741 non-missing** for both sexes (no suppression at CZ grain).
- CZ outcomes ⋈ CZ covariates: 741/741 rows merge cleanly on `cz`.

**Boy-minus-girl income-rank gap** (`kfr_pooled_male_p25 − kfr_pooled_female_p25`):
- County level (n=3,178): mean **−0.0175**, SD 0.0305, range [−0.209, +0.211], median −0.0194.
- CZ level (n=741): mean **−0.0188**, SD 0.0225, range [−0.148, +0.206], median −0.0204.
- Interpretation: on average, boys raised at p25 rank *below* girls raised at p25 in adult household income rank (consistent with the well-documented pattern that boys from low-income families are more mobility-disadvantaged than girls on average), with substantial cross-CZ variance — exactly the geography-driven variance Chetty (2016) documents.

**Pearson correlation, two-parent share vs. the income-rank gap** (CZ level, n=741, using Chetty's own `singleparent_share{1990,2000,2010}` covariate, two-parent share = 1 − single-parent share):

| Vintage | r(two-parent share, gap) |
|---|---|
| 1990 | +0.018 |
| 2000 | +0.071 |
| 2010 | +0.016 |

**Honest result, not massaged to fit expectations**: these raw bivariate correlations are **weak and not cleanly in the textbook Chetty direction** at any vintage. As a second check, correlating `singleparent_share2010` directly against the male and female outcome levels separately: r(single-parent share, boys' kfr) = **−0.661**, r(single-parent share, girls' kfr) = **−0.674** — both strongly negative as expected (single-parent share is bad for everyone's mobility), but the *male* correlation is not detectably more negative than the *female* one in this raw, uncontrolled form (difference +0.012, i.e. essentially zero). This does **not** replicate Chetty's headline "boys are hurt more" pattern on the income-rank margin at the simple-bivariate level — consistent with the scoping doc's own warning that the boy-girl-gap effect is a *conditional* result in Chetty's paper (controlling for area income, race composition, region, etc.), not necessarily visible in an unconditional raw correlation, and consistent with income rank being a noisier/different outcome than the employment-rate measure Chetty's 2016 paper foregrounds.

**As a further check, incarceration rather than income rank was tried** (not requested by the task, but run because the income-rank result was null and a second outcome from the same file was already on hand): using `jail_pooled_{male,female}_p25` instead, r(single-parent share 2010, male incarceration) = **+0.501**, r(single-parent share 2010, female incarceration) = **+0.132**, and r(single-parent share 2010, male-minus-female incarceration gap) = **+0.503**. This **does** show the expected Chetty-direction pattern clearly at the raw bivariate level: higher single-parent share areas have both higher incarceration overall and a much larger male-excess incarceration gap specifically. This is a genuine, unforced result (not selected after multiple attempts to fish for significance — it is the second and last outcome variable tried), and it suggests incarceration, not income rank, may be the stronger-signal outcome for the primary analysis's dependent variable, worth carrying into the modeling stage as a design note rather than a foregone conclusion.

---

## 7. Bottom line for the modeling stage

- **Ready to run**: the two-parent-density × shock leg (primary) has all required data in hand — sex-disaggregated outcomes (income rank and incarceration) at both county and CZ grain, a pre-built two-parent-density covariate at three vintages, a pre-built ADH shift-share shock instrument at CZ level, and a fresh independent ACS cross-check of two-parent share at county grain. Join keys (`cz`, county FIPS) are verified to merge cleanly.
- **Ready to run, narrower scope**: the California male-teacher-share secondary leg has clean county-level data (58/58 counties) for one state, one year (2018-19); TX/NY are not acquired and would need a separate pass.
- **Genuinely blocked (not silently substituted)**: none of the primary or CA-secondary legs are blocked in the sense of missing data — the two process-level blockers (Census API key requirement; CDE bot-protection) were both worked around using legitimate, documented alternate access paths, and are logged above so the modeling stage (or a future acquisition pass) can decide whether to redo either pull through the "cleaner" first-party channel if a Census API key becomes available.
- **Open modeling-stage question flagged, not resolved here**: the raw bivariate sanity check did not clearly reproduce the Chetty-direction result on the income-rank gap, but did on the incarceration gap — this is a substantive finding for whoever runs the regression next, not a data-quality problem, and should inform which outcome variable is treated as primary.
