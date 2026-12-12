# Apify Shopify Monitor Starter

Use a Shopify competitor price tracker and restock alert monitor for e-commerce
price intelligence. Watch an approved public Shopify catalog for competitor
price increases, price drops, or products returning to stock.

[Open Shopify Catalog Monitor](https://apify.com/lingfong/approved-shopify-catalog-monitor)

The Actor accepts approved source_id values, not arbitrary store URLs.
`demo_store_01` selects the configured Allbirds store. Check the Actor's current
listing for supported stores and use separate watch names for separate stores.

## Setup and credentials

Use Python 3.10+ in a virtual environment. Install the local requirements with
`python -m pip install -r requirements.txt`, then set `APIFY_TOKEN` in your shell
or secret manager. PowerShell: `$env:APIFY_TOKEN = "your-token"`;
Bash: `export APIFY_TOKEN="your-token"`. Never commit the token.
Run scripts from this starter folder; exports are written under `outputs/`.

New users can register for the Free plan with **$5 of usage each month**;
Actor events and platform usage consume that allowance. Check the
[current Free plan](https://apify.com/pricing) before running.
The allowance is not a promise of unlimited free Actor runs.

## Incremental monitoring

The examples supply a custom `dedupStoreName` to retain new/state-change
fingerprints between runs (up to 50,000). Reuse the same name for the same watch.
A later run may legitimately return no rows. Leave the name empty for a replay
without this custom fingerprint filter; keep the Actor's other legacy switches
in mind. With Limited permissions, named-store access may fail: the Actor logs
a warning and falls back to output, so deduplicate downstream too.
Dataset writes and history writes are not atomic; keep run IDs for retries.
Schedule daily in Apify Console, then route successful-run webhooks through
Make/n8n: read the run's defaultDatasetId, fetch items, skip empty notifications,
and format a Slack or Feishu message. A run webhook contains run metadata,
not the Dataset rows or a ready-made Slack message.

## Samples and attribution

The five-row CSV files are synthetic, anonymized-style examples, not captured
live observations. Blank CSV cells represent null; arrays and objects are JSON
strings in CSV cells. Sample dates/countdowns use 2026-12-13 UTC as the reference.

REST endpoints authenticate with APIFY_TOKEN; navigation links do not replace credentials.

## Run the price/restock example

Run `python examples/monitor_shopify_store.py`. It exports rows where
`price_delta` is a nonzero number or `restock_alert` is true, to
`outputs/shopify_alerts.csv`. First observations have null price_delta and false
restock_alert and are intentionally excluded from this alert-only export.
A positive delta means a price increase, a negative delta a reduction. Deltas
use the store currency and selected validated variant price; do not sum across
currencies. Inventory changes can be emitted even when product-level
availability stays true. Empty output can mean unchanged products or filters.

## Claude Code / Cursor MCP

Copy [examples/mcp_config.json](examples/mcp_config.json) into Claude Code's
`.mcp.json` or Cursor's `.cursor/mcp.json`, and sign in through OAuth.

```bash
claude mcp add --transport http apify-shopify "https://mcp.apify.com?tools=lingfong/approved-shopify-catalog-monitor"
```

Try: “Monitor demo_store_01 with dedupStoreName starter-shopify-watch and list
price drops and restock alerts, preserving currency and product handles.”

[MCP guide](https://docs.apify.com/mcp)
