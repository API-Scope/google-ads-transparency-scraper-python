![Google Ads Transparency Python API — Zero Selenium or Proxies](https://raw.githubusercontent.com/API-Scope/API-Scope/main/banner-google-ads.png)

<p align="center">
  <a href="https://apify.com/api_scope/google-ads-transparency-scraper-api"><img src="https://img.shields.io/badge/Try_Free_(5,000_Ads/mo)-Apify_Store-F97316?style=for-the-badge" alt="Free Trial"/></a>
  <img src="https://img.shields.io/badge/Indexed_Ads-3,474+-EA580C?style=for-the-badge" alt="Indexed Ads"/>
  <img src="https://img.shields.io/badge/Zero_Proxies-Direct_RPC-10B981?style=for-the-badge" alt="No Proxies"/>
  <img src="https://img.shields.io/badge/MCP-Ready-8B5CF6?style=for-the-badge" alt="MCP"/>
</p>

A fast, **zero-dependency Python client & CLI** for extracting competitor **Google Ads Transparency Center** creatives (`TEXT`, `IMAGE`, and `VIDEO`) across **27+ countries** — **without Playwright, Selenium, logins, or residential proxies**.

> **Live Free Trial:** Pull up to **5,000 competitor ad creatives/month free** on Apify's `$5` monthly credit (`$1.00/1K` Free tier; `$0.00` on empty runs) — [open on Apify Store →](https://apify.com/api_scope/google-ads-transparency-scraper-api).

---

## 📊 2027 Benchmark: Ad Formats & Evergreen Longevity (`3,474` Creatives)

![Google Ads Transparency Formats & Longevity](https://raw.githubusercontent.com/API-Scope/API-Scope/main/chart-ads-2027.png)

Across **3,474 public creatives** from **352 indexed advertisers**:
- **`TEXT` ads dominate both volume (`61.4%`) and longevity (`513` days avg active)** — high-intent evergreen search copy rarely turns off.
- **`IMAGE` / Display ads** represent **`23.9%`** (**`233` days avg**).
- **`VIDEO` / YouTube ads** represent **`14.7%`** (**`184` days avg**) — faster creative fatigue requires tighter monitoring.

---

## 30-Second Quickstart (Python CLI)

```bash
git clone https://github.com/API-Scope/google-ads-transparency-scraper-python.git
cd google-ads-transparency-scraper-python
export APIFY_TOKEN="apify_api_YOUR_FREE_TOKEN"

# Spy on multiple competitors in one call (TEXT, IMAGE & VIDEO)
python client.py --domains nike.com,adidas.com,hubspot.com --country US --format ALL --max 25

# Weekly alert: only newly launched competitor VIDEO ads ($0 on duplicates)
python client.py --domains monday.com,hubspot.com --format VIDEO --only-new
```

---

## Python Library & `cURL`

```python
from client import get_google_ads

ads = get_google_ads(
    token="apify_api_YOUR_FREE_TOKEN",
    domains=["nike.com", "allbirds.com"],
    country="US",
    ad_format="IMAGE",
    max_results=25,
)
for ad in ads:
    print(ad["domain"], ad["format"], f"{ad['daysActive']}d", ad["previewUrl"])
```

```bash
curl -X POST "https://api-scope--google-ads-transparency-scraper-api.apify.actor" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"domains":["nike.com"],"country":"US","ad_format":"ALL","max_results":25}'
```

---

## Sample Output

```json
{
  "creativeId": "CR13743202422946267137",
  "advertiserId": "AR0958237481029384",
  "advertiserName": "Nike Retail BV",
  "advertiserVerified": true,
  "domain": "nike.com",
  "format": "IMAGE",
  "previewUrl": "https://tpc.googlesyndication.com/simgad/example",
  "snippet": "Winter Running Gear — Free Express Delivery",
  "daysActive": 38,
  "targetRegions": ["2840"]
}
```

---

## Why Engineers Skip Selenium for Ad Transparency

| Approach | Speed / Target | Infra / Proxy Cost | Reliability |
| :--- | :---: | :---: | :---: |
| **Playwright + Proxies** | `15–45 s` | `$10–$25 / 1K` | Fragile selectors & `429` blocks |
| **API Scope Direct RPC** | **`<0.6 s`** | **`$1.00 / 1K` Free** | **Dual-IP failover + 3-day cache** |

---

## MCP Setup (Claude / Cursor)

```json
{
  "mcpServers": {
    "google-ads-spy": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server", "--actors", "api_scope/google-ads-transparency-scraper-api"],
      "env": { "APIFY_TOKEN": "YOUR_APIFY_TOKEN" }
    }
  }
}
```

Explore the full **[API Scope Intelligence Suite →](https://github.com/API-Scope)** · **[DEV.to Articles →](https://dev.to/api-scope)**
