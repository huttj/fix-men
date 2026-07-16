#!/usr/bin/env python3
"""
Quick descriptives / sanity-check for the density-test primary leg.
Not a model — just verifying:
  (1) N counties / CZs with usable sex-disaggregated outcome data
  (2) distribution of the boy-girl outcome gap (kfr_pooled_male_p25 - kfr_pooled_female_p25)
  (3) Pearson r between two-parent share and the boy-girl gap, at CZ level,
      using Chetty's own singleparent_share covariate (Table 11 / cz_covariates.csv)
      as the T1 "two-parent density" measure (two_parent_share = 1 - singleparent_share).
      Expectation from Chetty (2016): higher single-parent share -> larger (more
      male-disadvantaging) boy-girl gap in upward mobility, i.e. two-parent share
      should correlate NEGATIVELY with the gap (more two-parent -> smaller gap
      favoring girls, i.e. boys catch up more) -- direction check only.
"""
import pandas as pd
import numpy as np

BASE = '/Users/joshuahutt/Desktop/fix-men/research/systems/density-test/data'

# --- County level ---
county = pd.read_csv(f'{BASE}/oi/county_outcomes_simple.csv', dtype={'state': str, 'county': str, 'cz': str})
print("=== COUNTY LEVEL (county_outcomes_simple.csv) ===")
print(f"Total rows: {len(county)}")
usable = county.dropna(subset=['kfr_pooled_male_p25', 'kfr_pooled_female_p25'])
print(f"Rows with non-missing male AND female kfr_pooled_p25: {len(usable)}")
county['gap_boy_minus_girl'] = county['kfr_pooled_male_p25'] - county['kfr_pooled_female_p25']
print(county['gap_boy_minus_girl'].describe())

# --- CZ level ---
cz = pd.read_csv(f'{BASE}/oi/cz_outcomes_simple.csv', dtype={'cz': str})
cz['gap_boy_minus_girl'] = cz['kfr_pooled_male_p25'] - cz['kfr_pooled_female_p25']
print("\n=== CZ LEVEL (cz_outcomes_simple.csv) ===")
print(f"Total rows: {len(cz)}")
usable_cz = cz.dropna(subset=['kfr_pooled_male_p25', 'kfr_pooled_female_p25'])
print(f"Rows with non-missing male AND female kfr_pooled_p25: {len(usable_cz)}")
print(cz['gap_boy_minus_girl'].describe())

# --- CZ covariates (Chetty Table 11) ---
cov = pd.read_csv(f'{BASE}/oi/cz_covariates.csv', dtype={'cz': str})
print("\n=== CZ COVARIATES (cz_covariates.csv) ===")
print(f"Rows: {len(cov)}; singleparent_share2010 non-missing: {cov['singleparent_share2010'].notna().sum()}")
print(f"singleparent_share1990 non-missing: {cov['singleparent_share1990'].notna().sum()}")
print(f"singleparent_share2000 non-missing: {cov['singleparent_share2000'].notna().sum()}")

merged = cz.merge(cov, on='cz', how='inner')
print(f"\nMerged CZ outcomes + covariates rows: {len(merged)}")

for yr in ['1990', '2000', '2010']:
    col = f'singleparent_share{yr}'
    sub = merged.dropna(subset=[col, 'gap_boy_minus_girl'])
    if len(sub) < 10:
        print(f"{col}: insufficient data (n={len(sub)})")
        continue
    two_parent_share = 1 - sub[col]
    r = np.corrcoef(two_parent_share, sub['gap_boy_minus_girl'])[0, 1]
    r_raw_singleparent = np.corrcoef(sub[col], sub['gap_boy_minus_girl'])[0, 1]
    print(f"\n--- two_parent_share (1 - {col}) vs gap_boy_minus_girl (n={len(sub)}) ---")
    print(f"Pearson r (two_parent_share, gap): {r:.4f}")
    print(f"Pearson r (singleparent_share raw, gap): {r_raw_singleparent:.4f}")

# Also check boy and girl outcome levels separately vs single parent share (Chetty's actual framing:
# single-parent share correlates negatively with boys' own outcome level, and the boy-girl GAP widens
# with single-parent share -- i.e. r(singleparent_share, gap) should be POSITIVE if gap defined as
# girl-minus-boy, or NEGATIVE if gap defined boy-minus-girl, since boys are hurt more).
sub2 = merged.dropna(subset=['singleparent_share2010', 'kfr_pooled_male_p25', 'kfr_pooled_female_p25'])
r_male = np.corrcoef(sub2['singleparent_share2010'], sub2['kfr_pooled_male_p25'])[0, 1]
r_female = np.corrcoef(sub2['singleparent_share2010'], sub2['kfr_pooled_female_p25'])[0, 1]
print(f"\nPearson r (singleparent_share2010, kfr_pooled_male_p25): {r_male:.4f}")
print(f"Pearson r (singleparent_share2010, kfr_pooled_female_p25): {r_female:.4f}")
print(f"(Chetty 2016 finding: single-parent share correlates more negatively with boys' outcomes than girls',")
print(f" i.e. r_male should be more negative than r_female -- checking: r_male - r_female = {r_male - r_female:.4f})")
