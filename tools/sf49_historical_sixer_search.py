#!/usr/bin/env python3
"""Find one-field replacements that include a historical 6/49 draw while preserving pair uniqueness and 5-6 number balance."""
from __future__ import annotations
import csv, json
from collections import Counter
from pathlib import Path

PORTFOLIO = Path("portfolio-v21m-exact.csv")
DRAWS = Path("historical-draws-6aus49-complete-1955-2026.csv")
OUT = Path("historical-sixer-candidates")
OUT.mkdir(exist_ok=True)

def read_portfolio(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows=list(csv.DictReader(f, delimiter=";"))
    fields=[]
    for row in rows:
        values=[]
        for i in range(1,7):
            value=row.get(f"Zahl{i}", row.get(f"Zahl_{i}"))
            if value is None: raise ValueError(f"Missing Zahl{i} in {path}")
            values.append(int(value))
        if len(set(values))!=6 or any(x<1 or x>49 for x in values):
            raise ValueError(f"Invalid field in {path}: {values}")
        fields.append(tuple(sorted(values)))
    if len(fields)!=48: raise ValueError(f"Expected 48 fields, found {len(fields)}")
    return fields

def pairs(field):
    return {(field[i],field[j]) for i in range(6) for j in range(i+1,6)}

def write_portfolio(path: Path, fields):
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f,delimiter=";")
        w.writerow(["Field","Zahl1","Zahl2","Zahl3","Zahl4","Zahl5","Zahl6"])
        for i,field in enumerate(fields,1): w.writerow([i,*field])

base=read_portfolio(PORTFOLIO)
number_counts=Counter(n for field in base for n in field)
field_pairs=[pairs(field) for field in base]
existing_pairs=set().union(*field_pairs)
if len(existing_pairs)!=720: raise SystemExit(f"Base portfolio has {len(existing_pairs)} distinct pairs, expected 720")
if set(number_counts.values())!={5,6}: raise SystemExit("Base number usage is not balanced 5-6")

draws=[]
with DRAWS.open(encoding="utf-8-sig",newline="") as f:
    for row in csv.DictReader(f,delimiter=";"):
        nums=tuple(sorted(int(row[f"Zahl_{i}"]) for i in range(1,7)))
        draws.append((row["Datum"],row.get("DrawType",""),nums))
if len(draws)<6588: raise SystemExit(f"Complete history unexpectedly short: {len(draws)}")

seen=set()
candidates=[]
already=[d for d in draws if d[2] in base]
for date,draw_type,historical in draws:
    if historical in seen: continue
    seen.add(historical)
    hpairs=pairs(historical)
    for idx,old in enumerate(base):
        other_pairs=existing_pairs-field_pairs[idx]
        if hpairs & other_pairs: continue
        new_counts=number_counts.copy()
        new_counts.subtract(old)
        new_counts.update(historical)
        if set(new_counts.values())!={5,6}: continue
        candidate=list(base)
        candidate[idx]=historical
        candidate=sorted(candidate)
        if len(set(candidate))!=48: continue
        candidate_pairs=set().union(*(pairs(field) for field in candidate))
        if len(candidate_pairs)!=720: continue
        key=tuple(candidate)
        if key in {x["key"] for x in candidates}: continue
        candidates.append({"key":key,"date":date,"draw_type":draw_type,"historical":historical,"replaced_field":idx+1,"removed_field":old})

for i,item in enumerate(candidates,1):
    name=f"historical-sixer-{i:03d}.csv"
    write_portfolio(OUT/name,item["key"])
    item["file"]=str(OUT/name)
    item.pop("key")

summary={
    "base_portfolio":str(PORTFOLIO),
    "history_file":str(DRAWS),
    "history_draws":len(draws),
    "unique_historical_combinations":len(seen),
    "already_matching_historical_sixers":len(already),
    "strict_one_field_replacement_candidates":len(candidates),
    "criteria":"48 fields, 720 distinct pairs, every number used 5 or 6 times; one field replaced by a historical six-number draw",
    "candidates":candidates,
}
Path("historical-sixer-search.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps({k:v for k,v in summary.items() if k!="candidates"},indent=2,ensure_ascii=False))
for item in candidates: print(f"CANDIDATE {item['file']} draw={item['date']} type={item['draw_type']} field_replaced={item['replaced_field']} numbers={item['historical']}")
