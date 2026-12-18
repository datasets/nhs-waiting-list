#!/bin/sh
# Download NHS England's RTT overview time series into archive/. Its file name
# changes every month, so find it on the current financial year's RTT data page
# through the WordPress API (the HTML pages sit behind a bot challenge).
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
url=$(python3 - "$ua" <<'PY'
import datetime, json, re, sys, urllib.request
ua = sys.argv[1]
today = datetime.date.today()
y = today.year if today.month >= 4 else today.year - 1
for fy in (y, y - 1):  # early in a financial year the newest file may still be on last year's page
    slug = f"rtt-data-{fy}-{(fy + 1) % 100:02d}"
    req = urllib.request.Request(f"https://www.england.nhs.uk/statistics/wp-json/wp/v2/pages?slug={slug}", headers={"User-Agent": ua})
    pages = json.load(urllib.request.urlopen(req, timeout=60))
    links = re.findall(r'href="([^"]*RTT-Overview-Timeseries-Including-Estimates[^"]*\.xlsx)"', pages[0]["content"]["rendered"]) if pages else []
    if links:
        print(sorted(set(links))[-1]); break
else:
    sys.exit("RTT overview time series not found")
PY
)
echo "$url" > archive/source-url.txt
curl -fsSL -A "$ua" "$url" -o archive/rtt-overview-timeseries.xlsx
