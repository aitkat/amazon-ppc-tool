import pandas as pd

from amazon_ppc_tool.ingestion.file_detector import detect_report_type
from amazon_ppc_tool.ingestion.normalizers import normalize_dataframe
from amazon_ppc_tool.ingestion.validators import validate_columns


def test_detect_report_type():
    cols = ["Search Term", "Impressions", "Clicks", "Spend", "Orders", "Sales"]
    assert detect_report_type("search term report.csv", cols) == "search_term"


def test_validate_columns():
    df = pd.DataFrame(columns=["search term", "impressions", "clicks", "spend", "orders", "sales"])
    res = validate_columns(df, "search_term")
    assert res.ok


def test_normalize_text_and_columns():
    df = pd.DataFrame({"Customer Search Term": [" Blue, Mat "], "Impressions": [100], "Clicks": [5], "Spend": [2.5], "Orders": [0], "Sales": [0]})
    out = normalize_dataframe(df, "search_term")
    assert out.iloc[0]["search term"] == "blue mat"
