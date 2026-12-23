#!/usr/bin/env python3
"""Build balanced one-field historical-sixer variants; pair uniqueness is intentionally relaxed and reported."""
from __future__ import annotations
import csv, json
from collections import Counter
from pathlib import Path

BASE=Path("candidates/portfolio-v21m-topk-seed20270316.csv")
DRAWS=Path("historical-draws-6aus49-complete-1955-2026.csv")
OUT=Path("historical-sixer-relaxed-candidates")
OUT.mkdir(exist_ok=True)

def read_portfolio(path):
    with path.open(encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f,delimiter=";"))
    fields=[]
    for row in rows:
        field=tuple(sorted(int(row.get(f"Zahl{i}",row.get(f"Zahl_{i}"))) for i in range(1,7)))
        if len(set(field))!=6 or any(n<1 or n>49 for n in field): raise ValueError(f"Invalid field: {field}")
        fields.append(field)
    if len(fields)!=48: raise ValueError(f"Expected 48 fields, found {len(fields)}")
    return fields

def pairs(field):
    return [(field[i],field[j]) for i in range(6) for j in range(i+1,6)]

base=read_portfolio(BASE)
counts=Counter(n for f in base for n in f)
if set(counts.values())!={5,6}: raise SystemExit("Base number usage is not balanced 5-6")
found={}
with DRAWS.open(encoding="utf-8-sig",newline="") as f:
    for row in csv.DictReader(f,delimiter=";"):
        historical=tuple(sorted(int(row[f"Zahl_{i}"]) for i in range(1,7)))
        date=row["Datum"];draw_type=row.get("DrawType","")
        for idx,old in enumerate(base):
            new_counts=counts.copy();new_counts.subtract(old);new_counts.update(historical)
            if set(new_counts.values())!={5,6}: continue
            candidate=list(base);candidate[idx]=historical
            if len(set(candidate))!=48: continue
            all_pairs=[p for field in candidate for p in pairs(field)]
            distinct=len(set(all_pairs));duplicates=720-distinct
            if duplicates>8: continue
            key=tuple(sorted(candidate))
            if key not in found or duplicates<found[key]["duplicate_pair_occurrences"]:
                found[key]={"date":date,"draw_type":draw_type,"historical_numbers":historical,"replaced_field":idx+1,"removed_numbers":old,"distinct_pairs":distinct,"duplicate_pair_occurrences":duplicates}

ordered=sorted(found.items(),key=lambda kv:(kv[1]["duplicate_pair_occurrences"],kv[1]["date"],kv[1]["replaced_field"]))
items=[]
for i,(portfolio,meta) in enumerate(ordered,1):
    name=f"historical-sixer-relaxed-{i:03d}.csv"
    with (OUT/name).open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f,delimiter=";");w.writerow(["Field","Zahl1","Zahl2","Zahl3","Zahl4","Zahl5","Zahl6"])
        for j,field in enumerate(portfolio,1):w.writerow([j,*field])
    items.append({"file":str(OUT/name),**meta})
summary={"base_portfolio":str(BASE),"history_file":str(DRAWS),"candidate_count":len(items),"criteria":"48 fields, 6 distinct numbers per field, balanced number use 5-6, one historical draw inserted; pair uniqueness relaxed and duplicate pairs counted","candidates":items}
Path("historical-sixer-relaxed-summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps({k:v for k,v in summary.items() if k!="candidates"},indent=2,ensure_ascii=False))
for x in items:print(f"CANDIDATE {x['file']} date={x['date']} type={x['draw_type']} numbers={x['historical_numbers']} replaced_field={x['replaced_field']} distinct_pairs={x['distinct_pairs']} duplicate_pairs={x['duplicate_pair_occurrences']}")
