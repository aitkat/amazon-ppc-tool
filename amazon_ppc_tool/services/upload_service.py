from __future__ import annotations

from pathlib import Path

from sqlalchemy import text

from amazon_ppc_tool.core.db import SessionLocal
from amazon_ppc_tool.ingestion.file_detector import detect_report_type
from amazon_ppc_tool.ingestion.normalizers import normalize_dataframe
from amazon_ppc_tool.ingestion.parsers import parse_upload
from amazon_ppc_tool.ingestion.validators import validate_columns


PACKAGE_ROOT = Path(__file__).resolve().parents[1]
UPLOAD_DIR = PACKAGE_ROOT / "data" / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


def process_upload(filename: str, content: bytes) -> tuple[str, str, int]:
    df = parse_upload(filename, content)
    report_type = detect_report_type(filename, list(df.columns))
    validation = validate_columns(df, report_type)
    if not validation.ok:
        return report_type, f"Missing columns: {', '.join(validation.missing_columns)}", 0

    normalized = normalize_dataframe(df, report_type)
    saved_path = UPLOAD_DIR / filename
    saved_path.write_bytes(content)

    with SessionLocal() as db:
        db.execute(
            text("INSERT INTO uploads (filename, report_type, status, row_count) VALUES (:filename, :report_type, :status, :row_count)"),
            {"filename": filename, "report_type": report_type, "status": "processed", "row_count": int(len(normalized))},
        )

        if report_type == "search_term":
            normalized = normalized.rename(columns={"campaign": "campaign_name"})
            normalized[["campaign_name", "asin", "search term", "impressions", "clicks", "spend", "orders", "sales"]].to_sql(
                "search_term_performance", con=db.connection(), if_exists="append", index=False
            )
        elif report_type == "campaign":
            normalized = normalized.rename(columns={"campaign": "campaign_name"})
            cols = [c for c in ["campaign_name", "impressions", "clicks", "spend", "orders", "sales", "budget"] if c in normalized.columns]
            normalized[cols].to_sql("campaign_performance", con=db.connection(), if_exists="append", index=False)
        elif report_type == "advertised_product":
            normalized[["campaign", "asin", "sku", "impressions", "clicks", "spend", "orders", "sales"]].rename(columns={"campaign": "campaign_name"}).to_sql(
                "advertised_product_performance", con=db.connection(), if_exists="append", index=False
            )
        elif report_type == "economics":
            normalized = normalized.rename(
                columns={
                    "product title": "product_title",
                    "selling price": "selling_price",
                    "landed cogs": "landed_cogs",
                    "amazon fees": "amazon_fees",
                    "target margin": "target_margin",
                    "target acos": "target_acos",
                    "goal type": "goal_type",
                }
            )
            db.execute(text("DELETE FROM asin_economics"))
            normalized.to_sql("asin_economics", con=db.connection(), if_exists="append", index=False)

        db.commit()

    return report_type, "ok", len(normalized)
