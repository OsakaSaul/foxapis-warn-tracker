#!/usr/bin/env python3
"""warn_tracker: list recent US layoff (WARN) notices for one state from FoxAPIs, print them, and optionally save a CSV.

    export FOXAPIS_KEY=fxp_...            # a key from https://foxapis.com/trial (no card)
    python warn_tracker.py --state CA --days 30 --csv ca-warn.csv

Standard library only (certifi is used if it is installed). The key is read from the environment and is never written anywhere.
Each call returns up to 10 rows per page and is charged in credits (https://foxapis.com/pricing); a call that returns nothing is not charged.
"""
import argparse
import csv
import datetime as dt
import json
import os
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.foxapis.com/v1/layoffs/list"


def ssl_context():
    """The system certificates, or certifi's bundle when it is installed (some Windows and corporate machines carry an expired root that Python then rejects)."""
    try:
        import certifi  # optional: pip install certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()

FIELDS = ["date", "company", "city", "state", "employees", "type", "permanence", "effective_date", "industry_as_filed", "source_url"]


def fetch(state, days, limit, key, min_employees=None):
    query = {"state": state.upper(), "date_from": (dt.date.today() - dt.timedelta(days=days)).isoformat(), "limit": limit}
    if min_employees:
        query["min_employees"] = min_employees
    req = urllib.request.Request(API + "?" + urllib.parse.urlencode(query), headers={"Authorization": "Bearer " + key, "User-Agent": "foxapis-warn-tracker/0.1"})
    try:
        with urllib.request.urlopen(req, timeout=60, context=ssl_context()) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"FoxAPIs answered {e.code}. Status codes: https://foxapis.com/docs/errors-and-limits")


def main():
    ap = argparse.ArgumentParser(description="Recent WARN layoff notices for one US state, from FoxAPIs.")
    ap.add_argument("--state", required=True, help="two-letter state code, for example CA")
    ap.add_argument("--days", type=int, default=30, help="how far back to look (default 30)")
    ap.add_argument("--limit", type=int, default=10, help="rows to fetch (default 10)")
    ap.add_argument("--min-employees", type=int, help="only notices naming at least this many workers")
    ap.add_argument("--csv", help="also write the rows to this CSV file")
    a = ap.parse_args()
    key = os.environ.get("FOXAPIS_KEY")
    if not key:
        sys.exit("Set FOXAPIS_KEY first. A key starts with fxp_ : create one, no card, at https://foxapis.com/trial")
    data = fetch(a.state, a.days, a.limit, key, a.min_employees)
    rows = data.get("rows", [])
    if not rows:
        print("No notices found for that state and period.")
        return
    for r in rows:
        who = r.get("employees")
        print(f"{r.get('date')}  {r.get('company')} ({r.get('city')}, {r.get('state')})  {who if who is not None else '?'} workers  {r.get('type')}  effective {r.get('effective_date') or 'not stated'}")
    print(f"\n{len(rows)} notices. Each row links its source in the CSV (source_url). Counts are notices, not companies.")
    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        print("Saved", a.csv)


if __name__ == "__main__":
    main()
