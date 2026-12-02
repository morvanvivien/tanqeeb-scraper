"""Minimal example: run the tanqeeb-jobs-scraper Actor on the Apify API and print five job postings.

Usage: APIFY_TOKEN=... python run.py   (pip install requests)
"""
import os
import sys

import requests

token = os.environ.get("APIFY_TOKEN")
if not token:
    sys.exit("Set the APIFY_TOKEN environment variable first.")

API = "https://api.apify.com/v2"
ACTOR = "bibian~tanqeeb-jobs-scraper"  # the API writes owner~name
HEADERS = {"Authorization": f"Bearer {token}"}

# Job titles can be in Arabic or hold characters the Windows console code page cannot print: write UTF-8.
sys.stdout.reconfigure(encoding="utf-8")

# Accountant jobs in Dubai. Five postings keep this test quick and cheap: raise maxItems for a real export.
run_input = {
    "countries": ["AE"],
    "keywords": "accountant",
    "location": "Dubai",
    "maxItems": 5,
}


def api(path, **kwargs):
    response = requests.request(headers=HEADERS, url=f"{API}{path}", timeout=90, **kwargs)
    response.raise_for_status()
    return response.json()


def describe_pay(job):
    # Tanqeeb gives an amount without a period (monthly or yearly), so only the currency is printed.
    low, high = job.get("salaryMin"), job.get("salaryMax")
    currency = job.get("salaryCurrency")
    if low and high:
        return f"{currency} {low}-{high}"
    if low:
        return f"from {currency} {low}"
    if high:
        return f"up to {currency} {high}"
    return "pay not stated"


# 1024 MB is enough for this Actor and keeps the start fee low.
run = api(f"/acts/{ACTOR}/runs?memory=1024", method="POST", json=run_input)["data"]
print(f"Run {run['id']} started")

# The API holds each of these requests for up to 60 seconds while the run is going.
while run["status"] not in ("SUCCEEDED", "FAILED", "ABORTED", "TIMED-OUT"):
    run = api(f"/actor-runs/{run['id']}?waitForFinish=60", method="GET")["data"]
if run["status"] != "SUCCEEDED":
    sys.exit(f"Run {run['id']} ended with status {run['status']}")

jobs = api(f"/datasets/{run['defaultDatasetId']}/items?clean=true&limit=5", method="GET")
print(f"{len(jobs)} job postings")
for job in jobs:
    posted = (job.get("datePosted") or "")[:10] or "date not stated"
    print(f"{job['title']} | {job.get('companyName') or 'confidential'} | {job.get('city') or 'place not stated'}, {job.get('country')} | {job.get('employmentType')} | {describe_pay(job)} | {posted}")
