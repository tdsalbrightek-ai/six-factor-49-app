#!/usr/bin/env python3
"""Read-only release checks for SIX FACTOR 49."""
from pathlib import Path
import csv, re, subprocess, tempfile, json

root = Path(__file__).resolve().parents[1]
html = (root / "index.html").read_text(encoding="utf-8")
scripts = re.findall(r"<script[^>]*>(.*?)</script>", html, re.I | re.S)
assert scripts, "No inline JavaScript found"
for index, script in enumerate(scripts):
    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as f:
        f.write(script)
        name = f.name
    result = subprocess.run(["node", "--check", name], capture_output=True, text=True)
    Path(name).unlink(missing_ok=True)
    assert result.returncode == 0, f"JavaScript syntax error in script {index}: {result.stderr}"

cosmos = (root / "cosmos-engine.js").read_text(encoding="utf-8")
with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as f:
    f.write(cosmos)
    name = f.name
result = subprocess.run(["node", "--check", name], capture_output=True, text=True)
Path(name).unlink(missing_ok=True)
assert result.returncode == 0, f"COSMOS JavaScript syntax error: {result.stderr}"
assert "function dftPower(" in cosmos and "function graphStats(" in cosmos and "function kalmanRate(" in cosmos and "function monteCarlo(" in cosmos, "COSMOS analysis methods are incomplete"
assert 'src="./cosmos-engine.js"' in html and 'id="runCosmos"' in html, "COSMOS engine is not linked from the app"

with (root / "historical-draws-1955-2026.csv").open(encoding="utf-8", newline="") as f:
    draws = list(csv.DictReader(f, delimiter=";"))
assert len(draws) == 5074, f"Expected 5074 draws, got {len(draws)}"
dates = [r["Datum"] for r in draws]
assert dates == sorted(dates) and len(dates) == len(set(dates)), "Draw dates are not strictly sorted and unique"
for row in draws:
    nums = [int(row[f"Zahl_{i}"]) for i in range(1, 7)]
    assert len(set(nums)) == 6 and all(1 <= n <= 49 for n in nums), f"Invalid main numbers: {row}"
    zz = row["Zusatzzahl"]
    assert zz == "" or (zz.isdigit() and 1 <= int(zz) <= 49 and int(zz) not in nums), f"Invalid Zusatzzahl: {row}"
    sz = row["Superzahl"]
    assert sz == "" or (sz.isdigit() and 0 <= int(sz) <= 9), f"Invalid Superzahl: {row}"
assert sum(bool(r["Superzahl"]) for r in draws) == 3188, "Unexpected Superzahl coverage"
assert sum(bool(r["Zusatzzahl"]) for r in draws) == 3615, "Unexpected Zusatzzahl coverage"
assert all(r["DrawType"] in {"Sonntag", "Samstag", "Mittwoch"} for r in draws), "Invalid core draw type"

with (root / "historical-draws-wednesday-legacy-1986-2000.csv").open(encoding="utf-8", newline="") as f:
    legacy = list(csv.DictReader(f, delimiter=";"))
assert len(legacy) == 1514, f"Expected 1,514 legacy Wednesday A/B draws, got {len(legacy)}"
assert sum(r["DrawType"] == "Mittwoch A" for r in legacy) == 757, "Unexpected Wednesday A count"
assert sum(r["DrawType"] == "Mittwoch B" for r in legacy) == 757, "Unexpected Wednesday B count"
assert all(r["Zusatzzahl"] for r in legacy), "Legacy Wednesday draws should contain Zusatzzahl"

with (root / "historical-draws-6aus49-complete-1955-2026.csv").open(encoding="utf-8", newline="") as f:
    complete = list(csv.DictReader(f, delimiter=";"))
assert len(complete) == 6588, f"Expected 6,588 complete 6aus49 draw sessions, got {len(complete)}"
complete_keys = [(r["Datum"], r["DrawType"]) for r in complete]
assert complete_keys == sorted(complete_keys) and len(complete_keys) == len(set(complete_keys)), "Complete draw sessions are not sorted and unique"
assert sum(bool(r["Zusatzzahl"]) for r in complete) == 5129, "Unexpected complete Zusatzzahl coverage"
assert sum(bool(r["Superzahl"]) for r in complete) == 3710, "Unexpected complete Superzahl coverage"

with (root / "portfolio-v17.csv").open(encoding="utf-8-sig", newline="") as f:
    portfolio = list(csv.DictReader(f, delimiter=";"))
assert len(portfolio) == 48, f"Expected 48 V17 fields, got {len(portfolio)}"
fields = []
for row in portfolio:
    nums = [int(row[f"Zahl{i}"]) for i in range(1, 7)]
    assert len(set(nums)) == 6 and all(1 <= n <= 49 for n in nums), f"Invalid V17 field: {row}"
    fields.append(tuple(sorted(nums)))
assert len(set(fields)) == 48, "Duplicate V17 fields"

with (root / "portfolio-v21m-exact.csv").open(encoding="utf-8-sig", newline="") as f:
    active = list(csv.DictReader(f, delimiter=";"))
assert len(active) == 48, f"Expected 48 V21-M fields, got {len(active)}"
active_fields = []
pair_set = set()
usage = [0] * 50
for row in active:
    nums = [int(row[f"Zahl{i}"]) for i in range(1, 7)]
    assert len(set(nums)) == 6 and all(1 <= n <= 49 for n in nums), f"Invalid V21-M field: {row}"
    active_fields.append(tuple(sorted(nums)))
    for n in nums:
        usage[n] += 1
    for i, a in enumerate(nums):
        for b in nums[:i]:
            pair_set.add(tuple(sorted((a, b))))
assert len(set(active_fields)) == 48, "Duplicate V21-M fields"
assert len(pair_set) == 720, f"Expected 720 distinct V21-M pairs, got {len(pair_set)}"
assert all(5 <= usage[n] <= 6 for n in range(1, 50)), "V21-M number usage is not balanced"
assert "portfolio-v21m-exact.csv" in html, "App does not load the current V21-M portfolio"

for asset in ["manifest.webmanifest", "sw.js", "icon.svg", "historical-draws-metadata.json", "historical-draws-1955-2026.csv", "historical-draws-wednesday-legacy-1986-2000.csv", "historical-draws-6aus49-complete-1955-2026.csv", "historical-prizes.csv"]:
    assert (root / asset).is_file(), f"Missing PWA/data asset: {asset}"
manifest = json.loads((root / "manifest.webmanifest").read_text(encoding="utf-8"))
assert manifest.get("start_url") == "./" and manifest.get("scope") == "./", "Unexpected PWA scope"
assert "async function loadPortfolio()" in html, "Portfolio loader must be async"
assert 'data-tab="labor"' in html and "function renderPortfolioScanner()" in html, "Portfolio scanner is missing"
assert "function runStrategyComparison()" in html and "runStrategyCompare" in html, "Strategy comparison is missing"
assert 'id="ticketPhoto"' in html and 'capture="environment"' in html, "Ticket photo capture input is missing"
assert 'id="ticketPreview"' in html and 'id="ticketApply"' in html, "Ticket photo preview or import action is missing"
assert "FileReader" in html and "ticketNumbers" in html, "Ticket photo preview or manual number confirmation is missing"
sw = (root / "sw.js").read_text(encoding="utf-8")
assert "sf49-v21m-app" in sw, "Service worker cache version was not bumped"
assert all(asset in sw for asset in ["historical-draws-1955-2026.csv", "historical-draws-wednesday-legacy-1986-2000.csv", "historical-draws-6aus49-complete-1955-2026.csv", "portfolio-v17.csv", "portfolio-v21m-exact.csv", "historical-prizes.csv"]), "Service worker core cache misses a data file"

print("PASS: JS syntax, core/legacy/complete draw sets, Zusatzzahl/Superzahl, 48 unique V21-M fields, frozen V17 and PWA assets.")

assert "dashboard-hero" in html and "data-go=\"labor\"" in html, "V18.7 dashboard hero or quick action is missing"
assert "V21-M TEST" in html, "V18.7 build label is missing"

assert 'id="runWalkForward"' in html and "function runWalkForward()" in html, "V18.8 walk-forward runner is missing"
assert "function buildFrequencyPortfolio(train)" in html and "history.slice(0,start)" in html, "Walk-forward training window is missing"
assert "startSize=1000,testSize=100" in html and "scorePortfolioOn(T,test)" in html, "Walk-forward parameters or fixed V21-M baseline are missing"
