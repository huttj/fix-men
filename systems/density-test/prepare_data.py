"""
Prediction 5 density test -- data preparation.

Builds two analysis-ready frames:
  1. CZ-level (primary): Chetty cz_outcomes_simple + cz_covariates, merged with
     ADH's pre-built shift-share shock (workfile_china.dta), reshaped so each CZ
     has one row with both the 1990-2000 and 2000-2007 period shocks as separate
     columns (periods are run as separate regressions, not stacked -- see
     ANALYSIS.md for why: the outcome variable does not vary by period, so
     "stacking" it against two different shocks would just duplicate the same Y,
     not add genuine information).
  2. County-level (robustness): Chetty county_outcomes_simple, county's CZ-inherited
     shock (via cw_cty_czone crosswalk), and the fresh ACS B09002 two-parent share
     pulled at county grain (2020-2024 vintage -- NOT a pre-shock vintage; this is
     a real limitation, documented in ANALYSIS.md, not hidden).

Nothing is dropped silently: every filter step prints before/after row counts.
"""
import pandas as pd
import numpy as np
import os

DATA = os.path.dirname(os.path.abspath(__file__)) + "/data"
OUT = os.path.dirname(os.path.abspath(__file__)) + "/data/built"
os.makedirs(OUT, exist_ok=True)


def log(msg):
    print(f"[prepare_data] {msg}")


# ---------------------------------------------------------------------------
# 1. CZ-level outcomes + covariates
# ---------------------------------------------------------------------------
cz_out = pd.read_csv(f"{DATA}/oi/cz_outcomes_simple.csv")
cz_cov = pd.read_csv(f"{DATA}/oi/cz_covariates.csv")
log(f"cz_outcomes_simple: {len(cz_out)} rows; cz_covariates: {len(cz_cov)} rows")

cz = cz_out.merge(cz_cov, on=["cz", "czname"], how="inner")
log(f"cz_out merged with cz_cov on cz: {len(cz)} rows (expect 741, no loss)")

# boy-girl gaps (male minus female)
cz["kfr_gap"] = cz["kfr_pooled_male_p25"] - cz["kfr_pooled_female_p25"]
cz["jail_gap"] = cz["jail_pooled_male_p25"] - cz["jail_pooled_female_p25"]

# population weight = total children underlying the pooled outcome cell
cz["pop_weight"] = cz["pooled_pooled_count"]

# ---------------------------------------------------------------------------
# 2. ADH shift-share shock (workfile_china.dta), reshaped wide by period
# ---------------------------------------------------------------------------
wc = pd.read_stata(
    f"{DATA}/adh/ADH_archive/Autor-Dorn-Hanson-ChinaSyndrome-FileArchive/dta/workfile_china.dta"
)
log(f"workfile_china: {len(wc)} rows ({wc['czone'].nunique()} distinct czones x 2 periods)")

wc["czone"] = wc["czone"].astype(int)
wc["cz"] = wc["czone"]

region_cols = [c for c in wc.columns if c.startswith("reg_")]

# period 1: 1990-2000 change (yr==1990); period 2: 2000-2007 change (yr==2000)
p90 = wc[wc["yr"] == 1990][
    ["cz", "statefip", "d_tradeusch_pw", "l_shind_manuf_cbp", "l_sh_popedu_c",
     "l_sh_popfborn", "timepwt48"] + region_cols
].rename(columns={
    "d_tradeusch_pw": "shock_9000",
    "l_shind_manuf_cbp": "manuf_share_1990",
    "l_sh_popedu_c": "collshare_1990_adh",
    "l_sh_popfborn": "forborn_1990_adh",
    "timepwt48": "adh_popwt_9000",
})
p00 = wc[wc["yr"] == 2000][["cz", "d_tradeusch_pw", "timepwt48"]].rename(
    columns={"d_tradeusch_pw": "shock_0007", "timepwt48": "adh_popwt_0007"}
)

shock = p90.merge(p00, on="cz", how="inner")
log(f"ADH shock file reshaped wide: {len(shock)} CZs with both periods present")

# South = South Atlantic + East South Central + West South Central Census divisions
shock["south"] = (
    (shock["reg_satl"] == 1) | (shock["reg_escen"] == 1) | (shock["reg_wscen"] == 1)
).astype(int)

cz_final = cz.merge(shock, on="cz", how="inner")
log(f"CZ outcomes+covariates merged with ADH shock: {len(cz_final)} rows "
    f"(expect ~722, dropping AK/HI/small non-continental CZs not in ADH's sample)")

cz_final.to_csv(f"{OUT}/cz_analysis.csv", index=False)
log(f"wrote {OUT}/cz_analysis.csv ({len(cz_final)} rows, {cz_final.shape[1]} cols)")

# ---------------------------------------------------------------------------
# 3. County-level replication frame
# ---------------------------------------------------------------------------
co = pd.read_csv(f"{DATA}/oi/county_outcomes_simple.csv")
log(f"county_outcomes_simple: {len(co)} rows")

co["county_fips"] = co["state"].astype(int) * 1000 + co["county"].astype(int)
co["kfr_gap"] = co["kfr_pooled_male_p25"] - co["kfr_pooled_female_p25"]
co["jail_gap"] = co["jail_pooled_male_p25"] - co["jail_pooled_female_p25"]
co["pop_weight"] = co["pooled_pooled_count"]

cw = pd.read_stata(f"{DATA}/adh/cw_cty_czone/cw_cty_czone.dta")
cw["cty_fips"] = cw["cty_fips"].astype(int)
cw["czone"] = cw["czone"].astype(int)
cw = cw.rename(columns={"cty_fips": "county_fips", "czone": "cz_adh"})
log(f"county-czone crosswalk: {len(cw)} rows")

co = co.merge(cw, on="county_fips", how="inner")
log(f"county outcomes merged with crosswalk: {len(co)} rows "
    f"(Chetty's own 'cz' and ADH's 1990-CZ crosswalk 'cz_adh' should agree almost "
    f"everywhere -- both are 1990 Census CZ definitions -- but cz_adh is what's "
    f"used to join the shock since it comes from ADH's own crosswalk file)")

# county inherits its CZ's shock values and 1990 covariates, via ADH's own crosswalk
shock_j = shock.rename(columns={"cz": "cz_adh"})
co = co.merge(
    shock_j[["cz_adh", "shock_9000", "shock_0007", "manuf_share_1990", "south", "statefip"]],
    on="cz_adh", how="inner",
)
log(f"county outcomes merged with CZ-level shock: {len(co)} rows")

acs = pd.read_csv(f"{DATA}/acs/acs_b09002_county.csv")
acs["county_fips"] = acs["county_fips"].astype(int)
log(f"ACS B09002 county file: {len(acs)} rows")

co = co.merge(
    acs[["county_fips", "two_parent_share"]], on="county_fips", how="inner"
)
co["singleparent_share_acs"] = 1 - co["two_parent_share"]
log(f"county outcomes merged with ACS two-parent share: {len(co)} rows")

# also bring in CZ-level 1990 single-parent share for the county file, so the
# county-level replication can be run with the *correct-vintage* (1990) predictor
# too, not just the post-shock ACS proxy -- this is the CZ's value broadcast to
# its member counties, documented as such (not a true county-grain 1990 measure).
co = co.merge(cz_final[["cz", "singleparent_share1990", "singleparent_share2000"]],
              on="cz", how="left")

co.to_csv(f"{OUT}/county_analysis.csv", index=False)
log(f"wrote {OUT}/county_analysis.csv ({len(co)} rows, {co.shape[1]} cols)")

log("DONE")
