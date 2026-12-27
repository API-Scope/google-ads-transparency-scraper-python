#!/usr/bin/env python3
"""Zero-dependency Python client for Google Ads Transparency Scraper API (no Selenium or proxies).

Usage:
    export APIFY_TOKEN="apify_api_..."
    python client.py --domains nike.com,hubspot.com --country US --format ALL --max 25
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.request
from typing import Any

ACTOR_ID = "api_scope~google-ads-transparency-scraper-api"
STANDBY_URL = "https://api-scope--google-ads-transparency-scraper-api.apify.actor"


def get_google_ads(
    token: str,
    domains: list[str] | None = None,
    country: str = "US",
    ad_format: str = "ALL",
    max_results: int = 25,
    mode: str = "live_search",
    only_new: bool = False,
    state_key: str = "default",
    use_standby: bool = True,
) -> list[dict[str, Any]]:
    payload = {
        "domains": domains or ["nike.com"],
        "country": country.upper(),
        "ad_format": ad_format.upper(),
        "max_results": max_results,
        "mode": mode,
        "only_new": only_new,
        "state_key": state_key,
    }
    if use_standby:
        req = urllib.request.Request(
            STANDBY_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8")).get("items") or []

    url = f"https://api.apify.com/v2/acts/{ACTOR_ID}/run-sync-get-dataset-items?token={token}"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    ap = argparse.ArgumentParser(description="Scrape Google Ads Transparency Center creatives without Selenium or proxies.")
    ap.add_argument("--domains", default="nike.com", help="Comma-separated domains or brand names (up to 15)")
    ap.add_argument("--country", default="US", help="ISO-2 region code (27+ supported)")
    ap.add_argument("--format", default="ALL", choices=["ALL", "IMAGE", "VIDEO", "TEXT"])
    ap.add_argument("--max", type=int, default=25, dest="max_results", help="Max creatives per target (1-80)")
    ap.add_argument("--mode", default="live_search", choices=["live_search", "indexed_advertisers", "indexed_creatives"])
    ap.add_argument("--only-new", action="store_true")
    ap.add_argument("--batch", action="store_true")
    args = ap.parse_args()

    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        raise SystemExit("Set APIFY_TOKEN first (free trial at https://apify.com/api_scope/google-ads-transparency-scraper-api)")

    items = get_google_ads(
        token=token,
        domains=[d.strip() for d in args.domains.split(",") if d.strip()],
        country=args.country,
        ad_format=args.format,
        max_results=args.max_results,
        mode=args.mode,
        only_new=args.only_new,
        use_standby=not args.batch,
    )
    print(json.dumps(items, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
