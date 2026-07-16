#!/usr/bin/env python3
"""
Aggregate CDE Staff Demographics file (StaffDemo18.txt, 2018-19 school year,
record-level certificated staff, source:
https://www3.cde.ca.gov/demo-downloads/staffclass/StaffDemo18.txt)
to district-level and county-level male-teacher share.

Filter: EmploymentStatusCode == 'T' (teacher) and FTE Teaching > 0,
consistent with the scoping doc's California-only secondary robustness check.
"""
import pandas as pd

df = pd.read_csv('StaffDemo18.txt', sep='\t', dtype=str)
df['FTE Teaching'] = pd.to_numeric(df['FTE Teaching'], errors='coerce')

teachers = df[(df['EmploymentStatusCode'] == 'T') & (df['FTE Teaching'] > 0)].copy()
print(f"Total records: {len(df)}; teacher records (T, FTE>0): {len(teachers)}")
print(teachers['GenderCode'].value_counts(dropna=False))

# District-level aggregation (headcount and FTE-weighted)
def agg(group):
    n_total = len(group)
    n_male = (group['GenderCode'] == 'M').sum()
    n_female = (group['GenderCode'] == 'F').sum()
    fte_total = group['FTE Teaching'].sum()
    fte_male = group.loc[group['GenderCode'] == 'M', 'FTE Teaching'].sum()
    return pd.Series({
        'n_teachers': n_total,
        'n_male_teachers': n_male,
        'n_female_teachers': n_female,
        'male_teacher_share_headcount': n_male / n_total if n_total else None,
        'fte_total': fte_total,
        'fte_male': fte_male,
        'male_teacher_share_fte': fte_male / fte_total if fte_total else None,
    })

district = teachers.groupby(['DistrictCode', 'DistrictName', 'CountyName']).apply(agg).reset_index()
district.to_csv('ca_district_male_teacher_share_2018_19.csv', index=False)
print(f"District rows: {len(district)}")

county = teachers.groupby('CountyName').apply(agg).reset_index()
county.to_csv('ca_county_male_teacher_share_2018_19.csv', index=False)
print(f"County rows: {len(county)}")
print(county.sort_values('male_teacher_share_headcount', ascending=False).head(10))
print(county[['CountyName','n_teachers','male_teacher_share_headcount']].describe())
