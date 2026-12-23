#!/usr/bin/env python3
"""Paired exact tests for historical best-hit and prize-class comparisons."""
from __future__ import annotations
import argparse, csv, json, math
from pathlib import Path

def read_portfolio(path: Path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows=list(csv.DictReader(f,delimiter=";"))
    fields=[]
    for row in rows:
        fields.append(tuple(int(row[f"Zahl{i}"]) for i in range(1,7)))
    if len(fields)!=48: raise ValueError(f"{path}: expected 48 fields, found {len(fields)}")
    return fields

def read_draws(path: Path):
    draws=[]
    with path.open(encoding="utf-8-sig",newline="") as f:
        for row in csv.DictReader(f,delimiter=";"):
            draws.append(tuple(int(row[f"Zahl_{i}"]) for i in range(1,7)))
    return draws

def exact_binomial_two_sided(n: int, k: int) -> float:
    if n<=0: return 1.0
    m=min(k,n-k)
    logs=[math.lgamma(n+1)-math.lgamma(i+1)-math.lgamma(n-i+1)-n*math.log(2.0) for i in range(m+1)]
    peak=max(logs)
    tail=math.exp(peak)*sum(math.exp(x-peak) for x in logs)
    return min(1.0,2.0*tail)

def best_hits(draw,portfolio):
    return max(len(set(draw).intersection(field)) for field in portfolio)

def benjamini_hochberg(tests):
    order=sorted(range(len(tests)),key=lambda i:tests[i]["p_two_sided"])
    m=len(order); adjusted=[1.0]*m; running=1.0
    for rank in range(m-1,-1,-1):
        idx=order[rank]
        running=min(running,tests[idx]["p_two_sided"]*m/(rank+1))
        adjusted[idx]=min(1.0,running)
    for i,test in enumerate(tests): test["q_bh"]=adjusted[i]

def analyze(label,draws,v17,v21m):
    wins=losses=ties=0
    threshold={t:{"candidate_wins":0,"candidate_losses":0} for t in (3,4,5,6)}
    for draw in draws:
        a=best_hits(draw,v17);b=best_hits(draw,v21m)
        if b>a:wins+=1
        elif b<a:losses+=1
        else:ties+=1
        for t in threshold:
            if b>=t and a<t:threshold[t]["candidate_wins"]+=1
            elif b<t and a>=t:threshold[t]["candidate_losses"]+=1
    tests=[]
    n=wins+losses
    tests.append({"dataset":label,"metric":"best_hit_sign","candidate_wins":wins,"candidate_losses":losses,"ties":ties,"discordant":n,"p_two_sided":exact_binomial_two_sided(n,wins)})
    for t,v in threshold.items():
        n=v["candidate_wins"]+v["candidate_losses"]
        tests.append({"dataset":label,"metric":f"threshold_{t}_mcnemar","threshold":t,**v,"ties_or_concordant":len(draws)-n,"discordant":n,"p_two_sided":exact_binomial_two_sided(n,v["candidate_wins"])})
    return {"dataset":label,"draw_count":len(draws),"tests":tests}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--v17",default="portfolio-v17.csv")
    ap.add_argument("--v21m",default="portfolio-v21m-exact.csv")
    ap.add_argument("--core",default="historical-draws-1955-2026.csv")
    ap.add_argument("--complete",default="historical-draws-6aus49-complete-1955-2026.csv")
    ap.add_argument("--out",default="paired-statistical-validation.json")
    args=ap.parse_args()
    v17=read_portfolio(Path(args.v17));v21m=read_portfolio(Path(args.v21m))
    results=[analyze("core",read_draws(Path(args.core)),v17,v21m),analyze("complete",read_draws(Path(args.complete)),v17,v21m)]
    tests=[t for r in results for t in r["tests"]]
    benjamini_hochberg(tests)
    output={"v17_portfolio":args.v17,"v21m_portfolio":args.v21m,"method":"two-sided exact binomial sign test for best-hit differences; two-sided exact McNemar tests for paired threshold outcomes; Benjamini-Hochberg correction across all 10 tests","significance_target":"q_bh < 0.01","results":results}
    Path(args.out).write_text(json.dumps(output,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    for result in results:
        print(result["dataset"],"draws=",result["draw_count"])
        for t in result["tests"]:
            print(t["metric"],"wins=",t.get("candidate_wins"),"losses=",t.get("candidate_losses"),"p=",f"{t['p_two_sided']:.8f}","q_BH=",f"{t['q_bh']:.8f}")
    print("No test is treated as significant unless q_BH < 0.01.")

if __name__=="__main__": main()
