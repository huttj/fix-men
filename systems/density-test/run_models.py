"""
Prediction 5 density test -- modeling stage.

Tests: do CZs with higher formed-male density (proxied by 1990 two-parent
household share) show smaller boy-girl outcome damage from the ADH China-trade
shock? Primary quantity of interest: the singleparent_share1990 x shock
INTERACTION coefficient. A negative interaction on the kfr_gap (or a positive
interaction on jail_gap, since jail is a "bad" outcome where male-minus-female
excess is already positive) would mean: places with a lower single-parent
share (denser two-parent presence) show a smaller worsening of the boy-girl
gap when hit by the same shock size. That is the resilience-buffer prediction.

PRIMARY SET (pre-registered-style, all 4 cells reported regardless of result):
  outcomes: kfr_gap, jail_gap (male minus female)
  periods:  1990-2000 shock (shock_9000), 2000-2007 shock (shock_0007)
  -> run SEPARATELY per period (not stacked). Reason: the outcome variable
     (Opportunity Atlas kfr/jail, cohort born ~1978-83) does not itself vary by
     period -- it is a single cross-sectional measure. Stacking a non-varying Y
     against two different shock columns would just duplicate Y, not add
     independent information, and would understate SEs if not clustered on CZ
     as well as state. Running the two periods as separate regressions is the
     ADH-style alternative explicitly allowed by the task and is the more
     honest choice here.

Unit: CZ (commuting zone). Weights: population-weighted (pop_weight = children
undergirding the pooled outcome cell). SEs: clustered by state (statefip).

Controls (documented rationale): all measured at or before 1990-2000 to avoid
conditioning on post-shock/post-treatment values:
  - med_hhinc1990   (area income level)
  - share_black2000 (racial composition -- earliest available in this file is 2000)
  - frac_coll_plus2000 (education)
  - popdensity2000  (density/urbanicity)
  - manuf_share_1990 (l_shind_manuf_cbp at 1990 -- ADH's own "exposure predictor"
    variable; included because manufacturing composition mechanically predicts
    shock size, so omitting it would leave shock exposure confounded with
    industrial-era regional character)
"""
import pandas as pd
import numpy as np
import statsmodels.api as sm
import warnings, os, json

warnings.filterwarnings("ignore")

BASE = os.path.dirname(os.path.abspath(__file__))
cz = pd.read_csv(f"{BASE}/data/built/cz_analysis.csv")
co = pd.read_csv(f"{BASE}/data/built/county_analysis.csv")

CONTROLS = ["med_hhinc1990", "share_black2000", "frac_coll_plus2000",
            "popdensity2000", "manuf_share_1990"]

results = []  # collect dict rows for the master results table


def fmt(x, nd=4):
    return f"{x:.{nd}f}" if pd.notnull(x) else "NA"


def run_wls(df, y, shock_col, sp_col="singleparent_share1990", controls=CONTROLS,
            weight_col="pop_weight", cluster_col="statefip", label="", tag=""):
    needed = [y, shock_col, sp_col, cluster_col] + controls
    if weight_col is not None:
        needed = needed + [weight_col]
    d = df.dropna(subset=needed).copy()
    d["interaction"] = d[sp_col] * d[shock_col]
    xcols = [sp_col, shock_col, "interaction"] + controls
    X = sm.add_constant(d[xcols])
    if weight_col is None:
        m = sm.OLS(d[y], X).fit(cov_type="cluster", cov_kwds={"groups": d[cluster_col]})
    else:
        m = sm.WLS(d[y], X, weights=d[weight_col]).fit(
            cov_type="cluster", cov_kwds={"groups": d[cluster_col]})
    row = {
        "tag": tag, "label": label, "outcome": y, "shock_period": shock_col,
        "n": int(m.nobs), "r2": m.rsquared,
        "b_singleparent": m.params[sp_col], "se_singleparent": m.bse[sp_col],
        "p_singleparent": m.pvalues[sp_col],
        "b_shock": m.params[shock_col], "se_shock": m.bse[shock_col],
        "p_shock": m.pvalues[shock_col],
        "b_interaction": m.params["interaction"], "se_interaction": m.bse["interaction"],
        "p_interaction": m.pvalues["interaction"],
    }
    results.append(row)
    return m, d


print("=" * 100)
print("PRIMARY SPECS: CZ level, population-weighted, SE clustered by state")
print("singleparent_share1990 predictor, controls:", CONTROLS)
print("=" * 100)

primary_models = {}
for y in ["kfr_gap", "jail_gap"]:
    for shock_col, plabel in [("shock_9000", "1990-2000"), ("shock_0007", "2000-2007")]:
        m, d = run_wls(cz, y, shock_col, label=f"PRIMARY {y} x {plabel}",
                        tag=f"primary_{y}_{shock_col}")
        primary_models[(y, shock_col)] = (m, d)
        print(f"\n--- {y} ~ singleparent_share1990 * {shock_col} + controls "
              f"(period {plabel}) ---")
        print(f"N={int(m.nobs)}  R2={m.rsquared:.4f}")
        print(m.summary().tables[1])

# ---------------------------------------------------------------------------
# ROBUSTNESS 1: unweighted
# ---------------------------------------------------------------------------
print("\n" + "=" * 100)
print("ROBUSTNESS 1: unweighted (same spec, no population weight)")
print("=" * 100)
for y in ["kfr_gap", "jail_gap"]:
    for shock_col, plabel in [("shock_9000", "1990-2000"), ("shock_0007", "2000-2007")]:
        m, d = run_wls(cz, y, shock_col, weight_col=None,
                        label=f"UNWEIGHTED {y} x {plabel}", tag=f"unweighted_{y}_{shock_col}")
        print(f"{y} x {plabel}: b_interact={fmt(m.params['interaction'])} "
              f"se={fmt(m.bse['interaction'])} p={fmt(m.pvalues['interaction'],4)} N={int(m.nobs)}")

# ---------------------------------------------------------------------------
# ROBUSTNESS 2: county-level replication
# ---------------------------------------------------------------------------
print("\n" + "=" * 100)
print("ROBUSTNESS 2: county-level replication")
print("(county inherits its CZ's ADH shock via crosswalk; two-parent share is")
print(" the FRESH ACS B09002 pull, 2020-2024 vintage -- NOT pre-shock, a real")
print(" limitation flagged in ANALYSIS.md. singleparent_share_acs used here.)")
print("=" * 100)
CONTROLS_COUNTY = ["manuf_share_1990"]  # county file doesn't carry the full CZ covariate set
for y in ["kfr_gap", "jail_gap"]:
    for shock_col, plabel in [("shock_9000", "1990-2000"), ("shock_0007", "2000-2007")]:
        m, d = run_wls(co, y, shock_col, sp_col="singleparent_share_acs",
                        controls=CONTROLS_COUNTY,
                        label=f"COUNTY(ACS-vintage) {y} x {plabel}",
                        tag=f"county_acs_{y}_{shock_col}")
        print(f"{y} x {plabel}: b_interact={fmt(m.params['interaction'])} "
              f"se={fmt(m.bse['interaction'])} p={fmt(m.pvalues['interaction'],4)} N={int(m.nobs)}")

# county-level replication using the CZ's own 1990 single-parent share broadcast
# down to member counties (same-vintage predictor, but not a true county-grain
# measure -- every county in a CZ gets an identical value)
print("\n--- county-level, same predictor as primary (CZ's 1990 share broadcast) ---")
for y in ["kfr_gap", "jail_gap"]:
    for shock_col, plabel in [("shock_9000", "1990-2000"), ("shock_0007", "2000-2007")]:
        m, d = run_wls(co, y, shock_col, sp_col="singleparent_share1990",
                        controls=CONTROLS_COUNTY,
                        label=f"COUNTY(CZ-broadcast 1990) {y} x {plabel}",
                        tag=f"county_broadcast_{y}_{shock_col}")
        print(f"{y} x {plabel}: b_interact={fmt(m.params['interaction'])} "
              f"se={fmt(m.bse['interaction'])} p={fmt(m.pvalues['interaction'],4)} N={int(m.nobs)}")

# ---------------------------------------------------------------------------
# ROBUSTNESS 3: 2000 single-parent vintage (CZ level)
# ---------------------------------------------------------------------------
print("\n" + "=" * 100)
print("ROBUSTNESS 3: 2000 single-parent vintage (CZ level)")
print("=" * 100)
for y in ["kfr_gap", "jail_gap"]:
    for shock_col, plabel in [("shock_9000", "1990-2000"), ("shock_0007", "2000-2007")]:
        m, d = run_wls(cz, y, shock_col, sp_col="singleparent_share2000",
                        label=f"2000-VINTAGE {y} x {plabel}", tag=f"vintage2000_{y}_{shock_col}")
        print(f"{y} x {plabel}: b_interact={fmt(m.params['interaction'])} "
              f"se={fmt(m.bse['interaction'])} p={fmt(m.pvalues['interaction'],4)} N={int(m.nobs)}")

# ---------------------------------------------------------------------------
# ROBUSTNESS 4: excluding the South
# ---------------------------------------------------------------------------
print("\n" + "=" * 100)
print("ROBUSTNESS 4: excluding the South (Census South Atlantic + East South")
print("Central + West South Central divisions)")
print("=" * 100)
cz_nosouth = cz[cz["south"] == 0]
print(f"N CZs excluding South: {len(cz_nosouth)} (of {len(cz)} total)")
for y in ["kfr_gap", "jail_gap"]:
    for shock_col, plabel in [("shock_9000", "1990-2000"), ("shock_0007", "2000-2007")]:
        m, d = run_wls(cz_nosouth, y, shock_col, label=f"NO-SOUTH {y} x {plabel}",
                        tag=f"nosouth_{y}_{shock_col}")
        print(f"{y} x {plabel}: b_interact={fmt(m.params['interaction'])} "
              f"se={fmt(m.bse['interaction'])} p={fmt(m.pvalues['interaction'],4)} N={int(m.nobs)}")

# ---------------------------------------------------------------------------
# ROBUSTNESS 5: boys' levels alone (not just the gap) -- is it boys-specific?
# ---------------------------------------------------------------------------
print("\n" + "=" * 100)
print("ROBUSTNESS 5: outcome in LEVELS for boys alone, and for girls alone,")
print("side by side -- to see whether the interaction (if any) is boys-specific")
print("or a shared area effect that the gap differencing would net out anyway")
print("=" * 100)
for base in ["kfr_pooled", "jail_pooled"]:
    for sex in ["male", "female"]:
        y = f"{base}_{sex}_p25"
        for shock_col, plabel in [("shock_9000", "1990-2000"), ("shock_0007", "2000-2007")]:
            m, d = run_wls(cz, y, shock_col, label=f"LEVELS {y} x {plabel}",
                            tag=f"levels_{y}_{shock_col}")
            print(f"{y} x {plabel}: b_interact={fmt(m.params['interaction'])} "
                  f"se={fmt(m.bse['interaction'])} p={fmt(m.pvalues['interaction'],4)} N={int(m.nobs)}")

# ---------------------------------------------------------------------------
# Write full results table to CSV for the writeup
# ---------------------------------------------------------------------------
res_df = pd.DataFrame(results)
res_df.to_csv(f"{BASE}/data/built/all_model_results.csv", index=False)
print(f"\nWrote {len(res_df)} model result rows to data/built/all_model_results.csv")
