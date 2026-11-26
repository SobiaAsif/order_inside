import pandas as pd

def clean_orders(df):
    """Clean the raw orders DataFrame and return a new cleaned DataFrame."""
    df = df.copy()

    for col in ["region", "category"]:
        df[col] = df[col].astype(str).str.strip().str.title()

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    for col in ["quantity", "unit_price", "order_value"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.drop_duplicates()
    df = df.dropna(subset=["order_id", "order_date", "region", "category", "quantity", "unit_price",
    "order_value"])

    df = df[(df["quantity"] > 0) & (df["unit_price"] > 0) & (df["order_value"] > 0)]
    return df.reset_index(drop=True)

if __name__ == "__main__":
    raw = pd.read_csv("data/orders_raw.csv")
    cleaned = clean_orders(raw)
    cleaned.to_csv("data/orders_clean.csv", index=False)

    report = pd.DataFrame({
        "metric": ["rows_before_cleaning", "rows_after_cleaning", "rows_removed"],
        "value": [len(raw), len(cleaned), len(raw) - len(cleaned)],
    })
    report.to_csv("output/data_quality_report.csv", index=False)
    print(report)
