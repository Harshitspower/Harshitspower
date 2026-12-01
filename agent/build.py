"""Verify four public examples and assemble the static portfolio."""
import argparse
from datetime import datetime, timedelta, timezone
from decimal import Decimal
import json
import os
from pathlib import Path
import random
import shutil
import subprocess
import sys

OWNER = "Harshitspower"
DOCUMENTS = "companyai-document-intelligence"
PYTHON = sys.executable
PROJECTS = {
    DOCUMENTS: ("CompanyAI Document Intelligence", [
        [PYTHON, "-m", "unittest", "discover", "-s", "tests", "-v"],
        ["node", "--test", "grounding/ground-profit-loss.test.cjs"]]),
    "retrieval-eval-lab": ("Retrieval Eval Lab", [
        [PYTHON, "-m", "unittest", "-v"], [PYTHON, "evaluate.py", "example.json", "--k", "3"]]),
    "llm-usage-audit": ("LLM Usage Audit", [
        [PYTHON, "-m", "unittest", "-v"], [PYTHON, "audit.py", "events.example.jsonl", "rates.example.json"]]),
    "streamed-review-client": ("Streamed Review Client", [
        ["node", "--test", "test.mjs"], ["node", "replay.mjs"]]),
}


def run(args, cwd, capture=False):
    return subprocess.run(args, cwd=cwd, check=True, timeout=90, text=True,
                          encoding="utf-8", stdout=subprocess.PIPE if capture else None)


def verify(sources):
    results = []
    for slug, (name, commands) in PROJECTS.items():
        repo = sources / slug
        sha = run(["git", "rev-parse", "HEAD"], repo, capture=True).stdout.strip()
        for command in commands:
            run(command, repo)
        results.append({"name": name, "slug": slug, "sha": sha})
    return results


def assemble_case(repo, folder, local_date, daily):
    from openpyxl import load_workbook
    from examples.make_case import HEADERS, make_case, write_word_table

    make_case(folder)
    current = 6250000
    difference = -50000
    if daily:
        rng = random.Random(local_date.isoformat())
        current = rng.randint(3200, 9000) * 1000
        difference = rng.choice([-75000, -50000, -25000, 0, 10000, 50000])
        wb = load_workbook(folder / "financials.xlsx")
        wb.active["E2"] = current / 100000
        wb.save(folder / "financials.xlsx")
        wb.close()
        for role, unit, total, scale, prior in [
            ("board", "thousand", current, 1000, "5000"),
            ("auditor", "crore", current + difference, 10000000, "0.5"),
        ]:
            write_word_table(folder / f"{role}.docx", role.title() + " report", [
                HEADERS, ("Profit after tax", "2025-26", "INR", unit, str(Decimal(total) / scale)),
                ("Profit after tax", "2024-25", "INR", unit, prior)])
    paths = {"financials": folder / "financials.xlsx", "board": folder / "board.docx",
             "auditor": folder / "auditor.docx"}
    command = [PYTHON, "-m", "companyai_demo"]
    for role, path in paths.items():
        command.extend(["--" + role, str(path)])
    report = json.loads(run(command, repo, capture=True).stdout)
    expected = {"2025-26": (current, current, current + difference), "2024-25": (5000000,) * 3}
    if len(report["findings"]) != len(expected):
        raise ValueError("unexpected finding count")
    for finding in report["findings"]:
        amounts = dict(zip(paths, expected.pop(finding["period"])))
        evidence = {r["source"]: Decimal(r["amount_in_rupees"]) for r in finding["evidence"]}
        status = "agreement" if len(set(amounts.values())) == 1 else "discrepancy"
        if evidence != amounts or status != finding["status"]:
            raise ValueError("generated case failed independent amount or status check")
    (folder / "findings.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def write_daily_card(path, data):
    finding = max(data["cases"]["daily"]["findings"], key=lambda item: item["period"])
    amounts = [Decimal(row["amount_in_rupees"]) for row in finding["evidence"]]
    gap = max(amounts) - min(amounts)
    count = len(data["projects"])
    path.write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="112" viewBox="0 0 840 112" role="img" aria-labelledby="title">
  <title id="title">Daily verification {data["day"]}. {count} projects passed. Today's fictional case has a difference of INR {gap:,.0f}.</title>
  <rect width="840" height="112" rx="6" fill="#173a36"/>
  <g font-family="system-ui,sans-serif" fill="#c9e6d9" font-size="17">
    <text x="22" y="36">Daily verification · {data["day"]} IST</text>
    <text x="490" y="36">Fictional case · Profit after tax</text>
  </g>
  <g font-family="system-ui,sans-serif" fill="white" font-size="26" font-weight="600">
    <text x="22" y="81">{count} projects passed</text>
    <text x="490" y="81">INR {gap:,.0f} difference</text>
  </g>
</svg>''', encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    out = args.out.resolve()
    sources = args.sources.resolve()
    projects = verify(sources)
    repo = sources / DOCUMENTS
    sys.path.insert(0, str(repo))
    now = datetime.now(timezone.utc)
    day = now.astimezone(timezone(timedelta(hours=5, minutes=30))).date()
    shutil.copytree(Path(__file__).resolve().parents[1] / "site", out, dirs_exist_ok=True)
    cases = {key: assemble_case(repo, out / key, day, key == "daily") for key in ("daily", "flagship")}
    data = {"verified": now.isoformat(timespec="seconds"), "day": day.isoformat(), "projects": projects,
            "cases": cases, "run": os.environ.get("GITHUB_RUN_ID", "")}
    (out / "snapshot.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
    write_daily_card(out / "daily-brief.svg", data)


if __name__ == "__main__":
    main()
