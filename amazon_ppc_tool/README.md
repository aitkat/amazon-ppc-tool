# Amazon PPC Optimization Tool (V1)

Rules-first Amazon PPC decision-support app built with Streamlit + SQLite.

## Features
- Upload Center for CSV/XLSX reports (search term, campaign, advertised product, economics).
- Data normalization and validation pipeline.
- Profitability-aware metrics (ACOS, ROAS, break-even ACOS, allowable CPC estimate).
- Rules-based recommendations with confidence + evidence source.
- N-gram engine (1-gram, 2-gram, optional 3-gram) for sparse term analysis.
- Recurring task engine (daily/weekly/monthly/quarterly).
- Recommendation review workflow + action log.
- SQLite persistence for auditable history.

## Project layout
See the folder tree in the request; implementation follows that structure under `amazon_ppc_tool/`.

## Setup
```bash
cd amazon_ppc_tool
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run app
```bash
streamlit run app.py
```

## Run tests
```bash
pytest -q
```

## Database
- SQLite file path: `amazon_ppc_tool/data/app.db`
- Tables auto-created on app startup via `core.db.init_db()`.

## Supported upload schemas (minimum columns)
- Search term report: `search term, impressions, clicks, spend, orders, sales`
- Campaign report: `campaign, impressions, clicks, spend, orders, sales`
- Advertised product report: `asin, impressions, clicks, spend, orders, sales`
- Economics sheet: `asin, selling price, landed cogs, amazon fees, target acos, goal type`

## V1 assumptions
- Amazon report variations are mapped using simple aliases; extend `ingestion/normalizers.py` for additional formats.
- Recommendations are conservative for sparse data and may output "Not enough data" / "Needs human review".
- N-gram evidence is review-oriented and not auto-destructive.
