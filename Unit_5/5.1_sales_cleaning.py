# Name        : Ashish Raj
# Roll Number : Ru-26-02874
# Unit        : 5
# Question    : 5.1

import pandas as pd

SOURCE_CSV = "sales_transactions.csv"
CLEANED_CSV = "sales_cleaned.csv"
REPORT_FILE = "sales_summary.txt"
THRESHOLD = 2000.0
NUMERIC_COLUMNS = ["Units_Sold", "Unit_Price"]
CATEGORICAL_COLUMNS = ["Region", "Category", "Product"]

def load_data():
    return pd.read_csv(SOURCE_CSV, parse_dates=["Date"])

def clean_data(dataframe):
    missing_before = dataframe.isna().sum()
    duplicate_count = int(dataframe.duplicated().sum())

    cleaned = dataframe.drop_duplicates().copy()

    numeric_fills = {column: cleaned[column].median() for column in NUMERIC_COLUMNS}
    categorical_fills = {
        column: cleaned[column].mode()[0] for column in CATEGORICAL_COLUMNS
    }
    cleaned = cleaned.fillna({**numeric_fills, **categorical_fills})

    cleaned["Total_Sales"] = (
        cleaned["Units_Sold"] * cleaned["Unit_Price"]
    ).round(2)

    return cleaned, duplicate_count, missing_before

def build_report(
    dataframe,
    cleaned,
    duplicate_count,
    missing_before,
    high_value,
    region_summary,
    category_summary,
    region_category_summary,
):
    high_value_table = high_value[
        ["Order_ID", "Date", "Region", "Category", "Product", "Total_Sales"]
    ].head(8).copy()
    high_value_table["Total_Sales"] = high_value_table["Total_Sales"].round(2)

    lines = [
        "=" * 78,
        "END-TO-END SALES DATA CLEANING & AGGREGATION".center(78),
        "=" * 78,
        f"Source file                 : {SOURCE_CSV}",
        f"Original shape              : {dataframe.shape[0]} rows x {dataframe.shape[1]} columns",
        f"Duplicate rows removed      : {duplicate_count}",
        f"Shape after cleaning        : {cleaned.shape[0]} rows x {cleaned.shape[1]} columns",
        "",
        "Missing values before cleaning:",
        missing_before.to_string(),
        "",
        "Missing values after cleaning:",
        cleaned.isna().sum().to_string(),
        "",
        "Cleaning decisions:",
        f"  Numeric NaNs imputed with median: {', '.join(NUMERIC_COLUMNS)}",
        f"  Categorical NaNs imputed with mode: {', '.join(CATEGORICAL_COLUMNS)}",
        "  Exact duplicate rows were dropped before imputation.",
        "",
        "-" * 78,
        f"FILTERED HIGH-VALUE TRANSACTIONS (Total_Sales >= {THRESHOLD:.2f})",
        "-" * 78,
        f"Filtered count: {len(high_value)}",
        high_value_table.to_string(index=False),
        "",
        "-" * 78,
        "REGION-WISE GROUPED SUMMARY (groupby + agg)",
        "-" * 78,
        region_summary.to_string(),
        "",
        "-" * 78,
        "CATEGORY-WISE GROUPED SUMMARY (groupby + agg)",
        "-" * 78,
        category_summary.to_string(),
        "",
        "-" * 78,
        "REGION x CATEGORY SUMMARY",
        "-" * 78,
        region_category_summary.to_string(),
        "",
        "-" * 78,
        "DESCRIPTIVE STATISTICS (describe)",
        "-" * 78,
        cleaned[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2).to_string(),
        "",
        "=" * 78,
        "Report complete.",
    ]
    return "\n".join(lines)

def main():
    dataframe = load_data()
    cleaned, duplicate_count, missing_before = clean_data(dataframe)

    high_value = cleaned.loc[cleaned["Total_Sales"] >= THRESHOLD].copy()
    high_value = high_value.sort_values("Total_Sales", ascending=False)
    preview = high_value.iloc[:5, [0, 1, 2, 3, 5, 7]].copy()
    preview["Units_Sold"] = preview["Units_Sold"].round(2)
    preview["Total_Sales"] = preview["Total_Sales"].round(2)

    region_summary = (
        cleaned.groupby("Region")
        .agg(
            Transactions=("Order_ID", "count"),
            Total_Sales=("Total_Sales", "sum"),
            Average_Sale=("Total_Sales", "mean"),
        )
        .round(2)
        .sort_values("Total_Sales", ascending=False)
    )
    category_summary = (
        cleaned.groupby("Category")
        .agg(
            Transactions=("Order_ID", "count"),
            Total_Sales=("Total_Sales", "sum"),
            Average_Sale=("Total_Sales", "mean"),
        )
        .round(2)
        .sort_values("Total_Sales", ascending=False)
    )
    region_category_summary = (
        cleaned.groupby(["Region", "Category"])
        .agg(
            Transactions=("Order_ID", "count"),
            Total_Sales=("Total_Sales", "sum"),
            Average_Sale=("Total_Sales", "mean"),
        )
        .round(2)
    )

    cleaned.to_csv(CLEANED_CSV, index=False)

    report = build_report(
        dataframe,
        cleaned,
        duplicate_count,
        missing_before,
        high_value,
        region_summary,
        category_summary,
        region_category_summary,
    )
    with open(REPORT_FILE, "w", encoding="utf-8") as report_file:
        report_file.write(report + "\n")

    print(report)
    print("\nPositional .iloc preview of the first five filtered rows:")
    print(preview.to_string(index=False))
    print(f"\nCleaned data saved to : {CLEANED_CSV}")
    print(f"Report saved to       : {REPORT_FILE}")

if __name__ == "__main__":
    main()
