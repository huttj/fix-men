#!/usr/bin/env python3
"""
Pull ACS 5-year table B09002 (Own Children Under 18 by Family Type and Age)
at county level for all US states + DC + PR, via the Census Reporter public
API (a documented, key-free wrapper around the Census Bureau ACS API/summary
files: https://censusreporter.org / https://github.com/censusreporter/census-api).

No Census API key was available in this environment (api.census.gov now
requires a key for all data queries), so this is a legitimate, documented,
public alternative data source, not a substitute/simulated dataset.

Output: acs_b09002_county.csv with:
  county_fips (5-digit), state_fips, total_children, married_couple,
  other_family_total, male_hh_no_spouse, female_hh_no_spouse,
  two_parent_share (married_couple / total_children)
"""
import json
import time
import urllib.request
import csv

STATE_FIPS = ['01','02','04','05','06','08','09','10','11','12','13','15','16','17','18','19',
              '20','21','22','23','24','25','26','27','28','29','30','31','32','33','34','35',
              '36','37','38','39','40','41','42','44','45','46','47','48','49','50','51','53',
              '54','55','56','72']

BASE = "https://api.censusreporter.org/1.0/data/show/latest?table_ids=B09002&geo_ids=050|04000US{}"

rows = []
release_seen = set()
errors = []

for sf in STATE_FIPS:
    url = BASE.format(sf)
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36'
            })
            with urllib.request.urlopen(req, timeout=30) as resp:
                d = json.loads(resp.read().decode())
            break
        except Exception as e:
            if attempt == 2:
                errors.append((sf, str(e)))
                d = None
            else:
                time.sleep(2)
    if d is None:
        continue
    release_seen.add(d.get('release', {}).get('id'))
    data = d.get('data', {})
    for geoid, tables in data.items():
        b = tables.get('B09002', {}).get('estimate', {})
        if not b:
            continue
        county_fips = geoid.replace('05000US', '')
        total = b.get('B09002001')
        married = b.get('B09002002')
        other = b.get('B09002008')
        male_hh = b.get('B09002009')
        female_hh = b.get('B09002015')
        two_parent_share = (married / total) if (total and total > 0) else None
        rows.append({
            'county_fips': county_fips,
            'state_fips': sf,
            'total_children': total,
            'married_couple': married,
            'other_family_total': other,
            'male_hh_no_spouse': male_hh,
            'female_hh_no_spouse': female_hh,
            'two_parent_share': two_parent_share,
        })
    time.sleep(0.3)  # be polite to the public API

print(f"Releases used: {release_seen}")
print(f"Rows collected: {len(rows)}")
if errors:
    print(f"Errors on states: {errors}")

with open('/Users/joshuahutt/Desktop/fix-men/research/systems/density-test/data/acs/acs_b09002_county.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['county_fips','state_fips','total_children','married_couple',
                                       'other_family_total','male_hh_no_spouse','female_hh_no_spouse',
                                       'two_parent_share'])
    w.writeheader()
    for r in rows:
        w.writerow(r)

print("Wrote acs_b09002_county.csv")
