import csv
import json
import os
from datetime import date, datetime
import requests

APP_NAME = os.getenv("RELIEFWEB_APPNAME", "REPLACE-WITH-APPROVED-APPNAME")
API_URL = f"https://api.reliefweb.int/v2/jobs?appname={APP_NAME}"

OUTPUT_JSON = "reliefweb_rwanda_jobs.json"
OUTPUT_CSV = "reliefweb_rwanda_jobs.csv"
CSV_COLUMNS = ["title", "organisation", "location", "deadline", "source", "link", "date added"]


def fetch_rwanda_jobs(limit: int = 100) -> list[dict]:
    if APP_NAME == "REPLACE-WITH-APPROVED-APPNAME":
        raise ValueError("Set RELIEFWEB_APPNAME environment variable with your approved ReliefWeb appname.")

    payload = {
        "filter": {"field": "country.name", "value": "Rwanda"},
        "fields": {"include": ["title", "source", "city", "country", "date", "url_alias", "url"]},
        "limit": limit,
        "sort": ["date.created:desc"],
    }
    response = requests.post(API_URL, json=payload, timeout=20)
    response.raise_for_status()
    return response.json().get("data", [])


def parse_and_filter_jobs(raw_items: list[dict]) -> list[dict]:
    today = date.today()
    seen_links = set()
    cleaned = []

    for item in raw_items:
        fields = item.get("fields", {})
        title = (fields.get("title") or "").strip()
        sources = fields.get("source") or []
        organisation = sources[0].get("name", "Unknown").strip() if sources else "Unknown"
        cities = fields.get("city") or []
        location = f"{cities[0].get('name', '').strip()}, Rwanda" if cities else "Rwanda"

        raw_closing = (fields.get("date") or {}).get("closing")
        deadline_str = raw_closing[:10] if raw_closing else "Open"
        if deadline_str != "Open":
            try:
                if datetime.strptime(deadline_str, "%Y-%m-%d").date() < today:
                    continue
            except ValueError:
                pass

        link = (fields.get("url_alias") or fields.get("url") or "").strip()
        if not title or not link or link in seen_links:
            continue

        seen_links.add(link)
        cleaned.append({
            "title": title,
            "organisation": organisation,
            "location": location,
            "deadline": deadline_str,
            "source": "ReliefWeb",
            "link": link,
            "date added": today.isoformat(),
        })
    return cleaned


def save_outputs(jobs: list[dict]) -> None:
    with open(OUTPUT_JSON, "w", encoding="utf-8") as jf:
        json.dump(jobs, jf, indent=2, ensure_ascii=False)
    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as cf:
        writer = csv.DictWriter(cf, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        writer.writerows(jobs)


def main() -> None:
    raw_items = fetch_rwanda_jobs(limit=100)
    jobs = parse_and_filter_jobs(raw_items)
    save_outputs(jobs)
    print(f"Fetched {len(raw_items)} raw records; saved {len(jobs)} active unique Rwanda jobs.")


if __name__ == "__main__":
    main()
