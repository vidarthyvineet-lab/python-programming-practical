# Name: VINEET VIDYARTHI
# ERP / Roll Number: 11679
# Section: 3A
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question Number: 5.1

import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_FILE = BASE_DIR / "sales_raw.csv"


def build_raw_data():
    rows = [
        ["O1001", "2026-11-01", "North", "Electronics", "Mouse", 3, 450.0],
        ["O1002", "2026-11-02", "South", "Stationery", "Notebook", 10, 55.0],
        ["O1003", "2026-11-03", "East", "Electronics", "Keyboard", 2, 900.0],
        ["O1004", "2026-11-04", "West", "Home", "Lamp", 4, 650.0],
        ["O1005", "2026-11-05", "North", "Stationery", "Pen Pack", 8, 40.0],
        ["O1006", "2026-11-06", "South", "Electronics", "USB Drive", 5, 520.0],
        ["O1007", "2026-11-07", "East", "Home", "Bottle", 6, 180.0],
        ["O1008", "2026-11-08", "West", "Electronics", "Headphones", 2, None],
        ["O1009", "2026-11-09", "North", "Home", "Desk Organizer", None, 320.0],
        ["O1010", "2026-11-10", "South", None, "Notebook", 12, 55.0],
        ["O1011", "2026-11-11", None, "Electronics", "Webcam", 3, 1250.0],
        ["O1012", "2026-11-12", "East", "Stationery", "Marker Set", 7, 95.0],
        ["O1013", "2026-11-13", "West", "Home", "Table Clock", 2, 780.0],
        ["O1014", "2026-11-14", "North", "Electronics", "Speaker", 4, 1100.0],
        ["O1015", "2026-11-15", "South", "Stationery", "File Folder", 9, 35.0],
        ["O1002", "2026-11-02", "South", "Stationery", "Notebook", 10, 55.0],  # duplicate row 1
        ["O1007", "2026-11-07", "East", "Home", "Bottle", 6, 180.0],       # duplicate row 2
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    return pd.DataFrame(rows, columns=columns)


def main():
    df = build_raw_data()
    df.to_csv(RAW_FILE, index=False)
    print("RAW DATA (including missing values and duplicates)")
    print(df.to_string(index=False))
    original_rows = len(df)

    df = df.drop_duplicates().copy()
    duplicate_count = original_rows - len(df)

    # Impute numeric columns with median and categorical columns with mode.
    for column in ["Units_Sold", "Unit_Price"]:
        df[column] = df[column].fillna(df[column].median())
    for column in ["Region", "Category", "Product"]:
        mode_values = df[column].mode(dropna=True)
        replacement = mode_values.iloc[0] if not mode_values.empty else "Unknown"
        df[column] = df[column].fillna(replacement)

    # Series multiplication uses pandas index alignment.
    units_series = df["Units_Sold"]
    price_series = df["Unit_Price"]
    df["Total_Sales"] = units_series * price_series
    df["Units_Sold"] = df["Units_Sold"].astype(int)
    df["Total_Sales"] = df["Total_Sales"].round(2)

    # loc and iloc examples.
    high_value_orders = df.loc[df["Total_Sales"] >= 1000, ["Order_ID", "Region", "Total_Sales"]]
    first_three_rows = df.iloc[:3, :5]

    region_summary = df.groupby("Region").agg(
        Total_Sales_Sum=("Total_Sales", "sum"),
        Average_Order_Value=("Total_Sales", "mean"),
        Order_Count=("Order_ID", "count"),
    ).round(2)
    category_summary = df.groupby("Category").agg(
        Total_Sales_Sum=("Total_Sales", "sum"),
        Average_Order_Value=("Total_Sales", "mean"),
        Order_Count=("Order_ID", "count"),
    ).round(2)

    df.to_csv(BASE_DIR / "sales_cleaned.csv", index=False)
    region_summary.to_csv(BASE_DIR / "region_summary.csv")
    category_summary.to_csv(BASE_DIR / "category_summary.csv")

    report = [
        "END-TO-END SALES DATA CLEANING & AGGREGATION",
        f"Rows before cleaning: {original_rows}",
        f"Duplicate rows removed: {duplicate_count}",
        f"Rows after cleaning: {len(df)}",
        f"Missing values remaining: {int(df.isna().sum().sum())}",
        "",
        "High-value orders selected with loc (Total_Sales >= Rs. 1000):",
        high_value_orders.to_string(index=False),
        "",
        "First three rows selected with iloc:",
        first_three_rows.to_string(index=False),
        "",
        "Region summary (groupby + agg):",
        region_summary.to_string(),
        "",
        "Category summary (groupby + agg):",
        category_summary.to_string(),
        "",
        "describe() statistics:",
        df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2).to_string(),
    ]
    report_text = "\n".join(report) + "\n"
    (BASE_DIR / "sales_cleaning_report.txt").write_text(report_text, encoding="utf-8")
    print("\n" + report_text)
    print("Saved sales_raw.csv, sales_cleaned.csv, group summaries and sales_cleaning_report.txt")


if __name__ == "__main__":
    main()
