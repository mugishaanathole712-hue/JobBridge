# Jobridge — Official Website & Daily Fetcher (Round 1: Rwanda)

## Files Included
- `index.html`: Production frontend (search, filters, About page, safety banner, auto-expiry, deduplication).
- `reliefweb_rwanda_jobs.json`: Starter data feed preloaded with 4 verified direct ReliefWeb Rwanda listings.
- `fetch_reliefweb_rwanda.py`: Task 4 Python script pulling live Rwanda jobs from ReliefWeb API v2.
- `requirements.txt`: Python dependency list (`requests`).
- `.github/workflows/daily_refresh.yml`: Task 13 GitHub Actions workflow to refresh listings daily at 06:00 AM CAT.

## Deploy to Render (3 Steps)
1. Upload all files in this folder to your GitHub repository (`jobridge`) owned by David.
2. Add your approved ReliefWeb `appname` as a GitHub Secret: **Settings -> Secrets and variables -> Actions -> `RELIEFWEB_APPNAME`**.
3. On **Render**, click **New + -> Static Site**, connect the `jobridge` repo, leave Build Command empty, and set Publish Directory to `.`.
