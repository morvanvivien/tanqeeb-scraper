# How to Scrape Tanqeeb: Gulf, Egypt & Maghreb Job Postings from 18 Countries with Employer, City, Salary and Source Board (Tanqeeb API)

> **Run it now, no code: [tanqeeb-jobs-scraper on the Apify Store](https://apify.com/bibian/tanqeeb-jobs-scraper)** &nbsp;|&nbsp; $0.002 per job posting ($2.00 per 1,000) &nbsp;|&nbsp; no login, no proxy to set up

Tanqeeb scraper: jobs from Saudi Arabia, UAE, Egypt, Qatar, Morocco and 13 more Middle East and North Africa countries with employer, city, salary and description, as JSON, CSV or Excel, with no login. [Tanqeeb](https://www.tanqeeb.com) gathers the postings of the region's job boards, government portals and classified sites, and its own employers, into one search, with a site per country: on 1 December 2026 it showed about 79,000 live postings in Saudi Arabia, 73,000 in the UAE, 68,000 in Egypt, 22,000 in Qatar and 5,000 in Kuwait. The site shows its postings as a searchable list, not as a file you can download. This guide shows how to export them as a clean dataset instead of writing a scraper: one row per posting with the employer, the city, the contract, the work mode, the salary as numbers with the currency when the posting states one, the experience, the board the posting came from, the publication day and the full description, with the same fields in all 18 countries. It uses a free-to-try Apify Actor, from the console or from code, with nothing to configure.

Searches this page answers: Tanqeeb scraper, Tanqeeb API, Saudi Arabia job postings dataset, UAE jobs data, Egypt job postings data, Gulf salaries by role, MENA job market data, how to scrape Tanqeeb, jobs in Dubai data, monitor new Gulf jobs daily.

## What you get from the Tanqeeb scraper

- **18 countries, one layout.** Egypt, Saudi Arabia, the UAE, Qatar, Kuwait, Bahrain, Oman, Jordan, Lebanon, Iraq, Palestine, Syria, Yemen, Sudan, Libya, Morocco, Algeria and Tunisia. Every row carries an ISO country code, and `maxItems` is shared between the countries you pick.
- **Search like on the site, or paste a page.** Type keywords (English, Arabic or French) and a city by name, pick a work mode or a contract, a publication window, or paste a search page or a topic page copied from a Tanqeeb country site. With nothing typed in, the run reads the pre-filled Saudi list.
- **Salary as numbers, when the posting states one.** `salaryMin` and `salaryMax` come with an ISO currency (`SAR`, `AED`, `QAR`, `KWD`, `BHD`, `EGP`, `USD`...). The site prints an amount without saying whether it is monthly or yearly, so `salaryPeriod` is always `null`. About 8 % of the postings state a salary: 3 of the 40 rows of the four unfiltered test runs below did, and 10 of 10 when the run was asked to keep only salaried postings.
- **The board the posting came from.** `originalSource` names it (`Jadarat`, `Naukri Gulf`, `mourjan`, `Open Sooq`...); the Actor never opens that board.
- **Titles in two languages.** `title` is the English title the site shows, `titleAlt` the same title in the other language when the site has both.
- **Work mode, contract, experience and category as fields.** Work mode (`onsite`, `remote`, `hybrid`), contract, experience in text and in years, category and industry are separate columns, and `residentsOnly` carries a residence or nationality condition when the posting states one.
- **A daily watch that charges only for what is new.** Tick `onlyNew`, set `publishedWithin` and schedule the Actor: each run delivers, and bills, only the postings no earlier run of that search delivered.
- **No contact data.** E-mail addresses, phone numbers and contact names are removed from the descriptions.

Export the dataset as JSON, CSV or Excel, or read it through the Apify API. A real sample (five postings from a live run on 2 December 2026, 06:35 UTC, descriptions shortened to 300 characters, no personal data) is in [`sample-output.json`](sample-output.json).

## Output fields

The unified job fields (the same names as the other job scrapers in this series, following schema.org `JobPosting`) come first; the Tanqeeb fields come after them.

| Field | What it is |
|---|---|
| `id`, `sourceId`, `source` | Stable identifier (`tanqeeb.com:<number>`), the posting's number on the site, and `tanqeeb.com`; unique across the 18 countries and the same from one run to the next |
| `url`, `applyUrl` | The posting's page on Tanqeeb (the link to cite), and Tanqeeb's own apply link; the Actor never opens it |
| `title`, `titleAlt` | The title as the site shows it in English, and the same title in the other language when the site has a translation |
| `companyName`, `confidentialCompany`, `companyUrl` | The employer and its page on the site; `companyName` is `null` and `confidentialCompany` is `true` when the employer is hidden, or withheld because it is written like a private person |
| `locationLabel`, `city`, `region`, `postalCode`, `country`, `countryName` | The place as the site shows it (`Saudi - Jeddah`); the site's city or governorate as `region`, repeated as `city` unless the posting has a district; `null` for the postal code; the ISO code (`SA`) and the name |
| `remote` | `onsite`, `remote`, `hybrid` or `unknown`: the site's "Work Nature" tag |
| `employmentType` | `full_time`, `part_time`, `internship`, `freelance`, `contract`, `temporary` or `unknown`, from the site's job type |
| `salaryMin`, `salaryMax`, `salaryCurrency`, `salaryPeriod` | The salary the posting states (`AED 8000 - 10000`, `Up to USD 500`) as numbers and an ISO currency; `salaryPeriod` is always `null`; all `null` when the posting states none |
| `datePosted`, `validThrough` | The day the posting went up, rebuilt from the age the list prints ("5 hours ago", "Yesterday") as `2026-12-01`; `validThrough` is always `null` |
| `experienceLevel`, `experienceYearsMin`, `experienceYearsMax` | The experience as the site writes it (`2 to 7 years`, `Entry level`) and in years when it is a number of years |
| `industry`, `category`, `educationLevel`, `skills` | The employer's industry, the job category, the education requirement (as written, often in Arabic), and `[]` (the site lists no skills) |
| `originalSource` | The board Tanqeeb took the posting from |
| `residentsOnly` | The residence or nationality condition of the posting, when it states one |
| `searchUrl`, `scrapedAt` | The pasted page the posting came from, when there is one, and the extraction time |
| `description` | The posting as plain text, contact data removed; only with `includeDescriptions` on (default) |

Five real rows from the pre-filled test run (the newest postings of Saudi Arabia):

| Title | Employer | City | Contract | Work mode | Salary | Posted | Source board |
|---|---|---|---|---|---|---|---|
| Storekeeper | شركة صروح البلاتين المحدودة | Jeddah | full_time | onsite | - | 2026-12-02 | Jadarat |
| Cashier | شركة طابا الدوليه للتجارة | Eastern Province | full_time | onsite | - | 2026-12-02 | Jadarat |
| Network Engineer | شركة المعمر لانظمة المعلومات | Jeddah | full_time | onsite | - | 2026-12-02 | Jadarat |
| Graphic Designer | شركة دريم السعودية لتقديم الوجبات | Jeddah | full_time | onsite | - | 2026-12-02 | Jadarat |
| Pharmacist | صيدلية غايه للأدوية | Jeddah | full_time | onsite | - | 2026-12-02 | Jadarat |

All ten postings of that run came from Jadarat, the Saudi national employment platform, and none states a salary; that is what the newest Saudi postings were at that moment. The titles are English, the employers and the descriptions of these postings are in Arabic, and `titleAlt` holds the Arabic title (`مهندس شبكات` for the network engineer).

## Use cases

- **Watch the Gulf and North African job markets.** Who hires, where and for what pay, country by country, in one dataset with one layout.
- **Benchmark salaries in local currency.** The postings that state an amount give a minimum, a maximum and the currency; the period is not stated, so compare amounts of one source and one trade.
- **Follow government and company hiring.** Government portals (`Jadarat` in Saudi Arabia, Dubai government bodies in the UAE) come as postings like any other, with their employer name.
- **Track remote and part-time work.** `remote` and `employmentType` carry the site's tags, and `workMode` and `employmentType` are inputs.
- **Feed a job alert or an aggregator.** A stable `id`, the publication day, the posting's page and the apply link on every row, and `onlyNew` so each scheduled run only pays for fresh postings.
- **Copy a page from the site.** Open a search or a topic page on a Tanqeeb country site, copy the address bar into **Search URLs** and get exactly what the page lists.

## Input

| Field | What it does |
|---|---|
| `searchUrls` | Search pages of a Tanqeeb country site: `https://uae.tanqeeb.com/jobs/search?state=20&search_period=7`, or a topic page such as `https://egypt.tanqeeb.com/s/jobs/engineer`. The country comes from the site of the URL; page numbers and the `/ar` language prefix are ignored (the English pages are read). |
| `countries` | The country sites the fields below search: `EG`, `SA`, `AE` (the default three), `QA`, `KW`, `BH`, `OM`, `JO`, `LB`, `IQ`, `PS`, `SY`, `YE`, `SD`, `LY`, `MA`, `DZ`, `TN`. `maxItems` is shared between them. Pasted URLs always use the country of their own site. |
| `keywords` | A job title or skill in English, Arabic or French (`accountant`, `مهندس`, `ingénieur`). Several alternatives separated by commas (`nurse, pharmacist`) make one search each. The site matches the title and the text. |
| `location` | A city or governorate as the site lists it for the country (`Cairo`, `Giza`, `Riyadh`, `Dubai`, `Casablanca`). Several, separated by commas, make one search each. A place the country does not list is skipped with a warning. Empty means the whole country. |
| `workMode` | `any`, `onsite`, `remote` or `hybrid`, as the site tags the posting. |
| `employmentType` | `any`, `full_time`, `part_time`, `internship` or `freelance`, as the site tags the posting. |
| `publishedWithin` | `any`, `1`, `3`, `7`, `14`, `30` or `90` days. Use it for a daily watch. |
| `withSalaryOnly` | Keep only the postings that state a salary. |
| `sortBy` | `newest` (default) or `relevance`; without keywords the site lists a country newest first anyway. |
| `maxItems` | The run stops once this many postings are saved, shared between the countries (default 50, at most 100,000). A search cannot go beyond its 10,000th posting. |
| `onlyNew` | For scheduled runs: skip postings an earlier run of this same search already delivered. The memory is a key-value store in your own Apify account. |
| `includeDescriptions` | Add the posting text as plain text (default on). The text comes on the same page as the card, so turning it off does not make the run faster, only the dataset lighter. |

The fields make a search of their own when you fill them in; they do not narrow a pasted URL. The whole-country URL pre-filled in `searchUrls` is dropped as soon as the fields ask for something.

Ready-to-copy inputs. The three searches below were run on the Apify cloud on 2 December 2026 (06:35 to 06:41 UTC) with `maxItems` lowered to 10 and nothing else changed (`onlyNew` included).

A daily watch on the Gulf, charged only for what is new (set it on a daily schedule; 300 is a safety cap). The test returned 10 postings in 4 seconds for $0.0225 at the free-plan price: 4 from Saudi Arabia, 4 from the UAE and 2 from Qatar, 2 of them with a salary. A second run with the same input, started right after, returned 10 other postings, none of the first run's: `onlyNew` kept them out.

```json
{
  "countries": ["SA", "AE", "QA"],
  "publishedWithin": "1",
  "onlyNew": true,
  "maxItems": 300
}
```

Accountants in Dubai. The test returned 10 postings in 4 seconds for $0.0225; 7 of them were posted by Dubai government bodies (the Government Human Resource Department, the Roads and Transport Authority and others), 2 have no employer name, and 1 states a salary, `AED 30,001-40,000`:

```json
{
  "countries": ["AE"],
  "keywords": "accountant",
  "location": "Dubai",
  "maxItems": 50
}
```

A wider export: the postings of the last week that state a salary, in six Gulf countries. The test returned 10 postings in 7 seconds for $0.0225: 2 each from Saudi Arabia, the UAE, Qatar, Kuwait and Bahrain, none from Oman, which the quota of 10 did not reach, and all 10 with a salary and a currency (`SAR`, `AED`, `QAR`, `KWD`, `BHD`):

```json
{
  "countries": ["SA", "AE", "QA", "KW", "BH", "OM"],
  "publishedWithin": "7",
  "withSalaryOnly": true,
  "maxItems": 1000
}
```

Exactly the newest postings of Saudi Arabia (this is the pre-filled input of the Actor, and the run behind [`sample-output.json`](sample-output.json)). The test returned 10 postings in 3 seconds for $0.0225:

```json
{
  "searchUrls": ["https://saudi.tanqeeb.com/jobs/search"],
  "maxItems": 50
}
```

## Three ways to use it

### 1. Apify console, no code

1. Open [the Actor page](https://apify.com/bibian/tanqeeb-jobs-scraper) and click **Try for free** (a free Apify account is enough). The form is already filled with the Saudi list and 50 postings; type a keyword, a city or pick countries and the run searches that instead.
2. Add keywords and a city, pick the countries, a work mode or a contract, or paste a Tanqeeb page address, then click **Start**.
3. When the run finishes, open the **Output** tab, then **Export** as CSV, Excel or JSON.
4. For a daily watch, open **Schedules**, create a daily schedule for the Actor, and tick **Only new results** with **Published within** set to the last 24 hours in the input.

### 2. Apify API with JavaScript

Nothing to install: Node 18 or later has `fetch`.

```bash
export APIFY_TOKEN="your token from Apify console, Settings, Integrations"
node examples/run.js
```

```js
// Minimal example: run the tanqeeb-jobs-scraper Actor on the Apify API and print five job postings.
// Usage: APIFY_TOKEN=... node run.js   (Node 18 or later, no dependency: it uses the built-in fetch)
const token = process.env.APIFY_TOKEN;
if (!token) {
    console.error('Set the APIFY_TOKEN environment variable first.');
    process.exit(1);
}

const API = 'https://api.apify.com/v2';
const ACTOR = 'bibian~tanqeeb-jobs-scraper'; // the API writes owner~name
const headers = { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' };

// Accountant jobs in Dubai. Five postings keep this test quick and cheap: raise maxItems for a real export.
const input = {
    countries: ['AE'],
    keywords: 'accountant',
    location: 'Dubai',
    maxItems: 5,
};

async function api(path, options = {}) {
    const response = await fetch(`${API}${path}`, { headers, ...options });
    if (!response.ok) {
        throw new Error(`Apify API answered ${response.status} for ${path}: ${(await response.text()).slice(0, 200)}`);
    }
    return response.json();
}

// Tanqeeb gives an amount without a period (monthly or yearly), so only the currency is printed.
function describePay(job) {
    if (job.salaryMin && job.salaryMax) return `${job.salaryCurrency} ${job.salaryMin}-${job.salaryMax}`;
    if (job.salaryMin) return `from ${job.salaryCurrency} ${job.salaryMin}`;
    if (job.salaryMax) return `up to ${job.salaryCurrency} ${job.salaryMax}`;
    return 'pay not stated';
}

async function main() {
    // 1024 MB is enough for this Actor and keeps the start fee low.
    let { data: run } = await api(`/acts/${ACTOR}/runs?memory=1024`, { method: 'POST', body: JSON.stringify(input) });
    console.log(`Run ${run.id} started`);

    // The API holds each of these requests for up to 60 seconds while the run is going.
    const finished = ['SUCCEEDED', 'FAILED', 'ABORTED', 'TIMED-OUT'];
    while (!finished.includes(run.status)) {
        ({ data: run } = await api(`/actor-runs/${run.id}?waitForFinish=60`));
    }
    if (run.status !== 'SUCCEEDED') {
        throw new Error(`Run ${run.id} ended with status ${run.status}`);
    }

    const jobs = await api(`/datasets/${run.defaultDatasetId}/items?clean=true&limit=5`);
    console.log(`${jobs.length} job postings`);
    for (const job of jobs) {
        const posted = (job.datePosted ?? '').slice(0, 10) || 'date not stated';
        console.log(`${job.title} | ${job.companyName ?? 'confidential'} | ${job.city ?? 'place not stated'}, ${job.country} | ${job.employmentType} | ${describePay(job)} | ${posted}`);
    }
}

main().catch((error) => {
    console.error(error.message);
    process.exit(1);
});
```

The same file is [`examples/run.js`](examples/run.js). If you prefer a client library, the official `apify-client` package does the start and the wait in one call.

### 3. Apify API with Python

```bash
pip install requests
export APIFY_TOKEN="your token from Apify console, Settings, Integrations"
python examples/run.py
```

```python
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
```

The same file is [`examples/run.py`](examples/run.py). Never put your token in the code: read it from the `APIFY_TOKEN` environment variable as above. On Windows, the file switches the console output to UTF-8, because job titles can be in Arabic or hold characters the default code page cannot print.

## Pricing

Pay per result: **$0.002 per job posting** ($2.00 per 1,000 postings), plus a start fee of $0.0025 per GB of run memory, with no monthly subscription. These are the free-plan prices; the higher paid Apify plans get lower ones (the price list the API returned goes down to $0.0016 per posting, $1.60 per 1,000, and $0.002 per GB; the Store page shows the one for your plan). A run that saves 100 postings costs about $0.20 plus the start fee. The Actor's default memory is 4 GB, which counts four start events ($0.01) when you start it from the console without changing it; the API examples above ask for 1 GB, one start event, and the test runs used less than 100 MB. Apify's free plan includes monthly credits, enough to try it. Prices are those the Apify API returned when this guide was written (2 December 2026); the [Store page](https://apify.com/bibian/tanqeeb-jobs-scraper) is the reference.

## Limits and honest notes

- **Tanqeeb is an aggregator.** Each posting is a copy of one on another board, named in `originalSource`: in the 50 rows of the five test runs, Jadarat (18 rows), mourjan (9), Dubai Careers jobs (7), Naukri Gulf (5), Open Sooq (4) and a few others. The Actor reads Tanqeeb only and never opens the original board.
- **Salary is stated on about 8 % of the postings, without a period.** `salaryPeriod` is always `null` because the site prints `QAR 1800 - 2200` and `QAR 100000 - 350000` the same way, and its sources mix monthly and yearly figures: both amounts came back in the wide export above. Compare amounts of one source and one trade, and read the posting before you rely on a figure.
- **`datePosted` is a day, not a time.** The list shows an age ("5 hours ago"); the exact time lives on the posting's own page, which the Actor does not open. The day is computed from that age, in UTC. `validThrough`, `postalCode` and `skills` are always empty.
- **A search stops at its 10,000th posting.** Narrow it with a city or `publishedWithin`, or schedule daily runs with `onlyNew`.
- **Some postings come from classified sites.** On `mourjan` and `Open Sooq` the employer is often a private person under a name or nickname, and the title itself can be a person's name. The Actor withholds an employer written like a private person's name, best effort (a name that looks like a company name stays), and a withheld name is removed from the title and the text. Check the employer and title columns before you publish a list. The five rows of the sample were checked by hand and by pattern, and hold none.
- **Keyword searches use a page robots.txt discourages.** Tanqeeb's robots.txt sets no crawl delay but disallows, for generic crawlers, the `?keywords=` URLs, the `?countries=` and `?job_id=` URLs and the local classified pages (`/local-ad/`). The `keywords` input uses the site's `?keywords=` search (the second input above and the two code examples); leave it empty and use a city, a date window or a pasted topic URL if you want to stay off it. The Actor reads one page per second and none of the `/local-ad/` or `?job_id=` pages.
- **A country site can fail for a while.** The site can answer "Your search didn't return any results" for a whole country list (Morocco, Algeria, Libya and Sudan did on 1 December 2026, an hour after Morocco had read fine). The run then warns, skips that country, and fails when nothing at all was saved, so an outage never passes for an empty result.
- **Language.** Titles and texts are the English ones the site shows, with the Arabic or French original in `titleAlt` when the site has both. The Jadarat postings of the sample have Arabic descriptions. A keyword is matched in the language of the board: search `engineer` and `مهندس`, or `ingénieur` in Morocco, Algeria and Tunisia. Some postings reach Tanqeeb with accents already damaged (`Ã©`); the Actor repairs what it recognises.
- **The firewall.** The site sits behind a firewall: the run starts with a plain request and climbs to proxies only if a page is refused. A country list that stays behind the challenge is reported as blocked.
- **Speed.** The tests above took 3 to 7 seconds for 10 postings, one list page of 20 per request and about one page per second.
- **Credit.** Tanqeeb is a site of its own operator. The `url` field is the link to the posting on the site.
- This is an unofficial tool, not affiliated with Tanqeeb or the boards it lists. Check the rules that apply to your use of the data, for example data protection law.

## FAQ

**Do I need an account, cookies or a proxy for Tanqeeb?**
No. The Actor reads public search pages only. Applying is done on Tanqeeb, or on the original board, by the candidate.

**Which countries are covered?**
The 18 country sites of Tanqeeb: Egypt, Saudi Arabia, the UAE, Qatar, Kuwait, Bahrain, Oman, Jordan, Lebanon, Iraq, Palestine, Syria, Yemen, Sudan, Libya, Morocco, Algeria and Tunisia.

**Can I paste a search from the site?**
Yes: a search page with its sidebar filters (`/jobs/search?state=20&search_period=7`) or a topic page (`/s/jobs/engineer`) of a country site. The country comes from the site of the URL, page numbers and the `/ar` prefix are ignored.

**How do I get only new postings every day?**
Set `publishedWithin` to `1`, tick `onlyNew` and schedule the Actor daily. Each run delivers, and charges, only what no earlier run of the same search already delivered.

**Why is `salaryPeriod` empty?**
The site prints an amount without a period, and guessing would be wrong as often as right.

**Why do I get fewer postings than the site announces?**
A search stops at its 10,000th posting (page 500). Narrow it with a city or `publishedWithin`, or schedule daily runs with `onlyNew`.

**Can I export to Excel or a database?**
Yes: JSON, CSV, Excel and XML downloads, the Apify API, or integrations such as Google Sheets, webhooks and Zapier.

## Related Actors

- [Naukrigulf Scraper: Gulf Jobs, Salaries](https://apify.com/bibian/naukrigulf-jobs-scraper): the Naukrigulf board across the Gulf, in the same one-schema approach.
- [Jobberman & BrighterMonday Scraper: Africa Jobs](https://apify.com/bibian/jobberman-jobs-scraper): Nigeria, Ghana, Kenya and Uganda.
- [Remote Jobs Worldwide Scraper: 8 Boards](https://apify.com/bibian/remote-jobs-worldwide-scraper): remote postings from several boards in one run.

## Feedback

Need another board, filter or field? Open an issue in the Issues tab of the Actor on Apify and say what you need: requests are read, and the most asked ones are built next.
