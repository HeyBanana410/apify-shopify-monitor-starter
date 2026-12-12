"""Export price and restock alerts for an approved public store."""
import os
from pathlib import Path
import pandas as pd
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("lingfong/approved-shopify-catalog-monitor").call(run_input={
    "source_id": "demo_store_01", "product_handles": [],
    "dedupStoreName": "starter-shopify-watch",
})
if not run or run["status"] != "SUCCEEDED":
    raise RuntimeError(f"Actor did not succeed: {run}")
rows = list(client.dataset(run["defaultDatasetId"]).iterate_items())
alerts = [row for row in rows if row.get("restock_alert") is True
          or (isinstance(row.get("price_delta"), (int, float))
              and not isinstance(row["price_delta"], bool) and row["price_delta"] != 0)]
Path("outputs").mkdir(exist_ok=True)
pd.DataFrame(alerts).to_csv("outputs/shopify_alerts.csv", index=False)
print(f"Exported {len(alerts)} price/restock alerts from {len(rows)} products")
