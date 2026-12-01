# Excel Data Preparation

Use Excel to inspect and validate the retail transaction data before building the Power BI report.

## Suggested Workflow

1. Open `data/indian_retail_sales_raw.csv` in Excel.
2. Review column names, data types, blank cells, and duplicate records.
3. Check date columns and confirm they display as valid dates.
4. Check numeric fields such as Sales, Profit, Quantity, and Discount.
5. Compare totals and row counts with the cleaned CSV.
6. Keep the original raw file unchanged.

## Validation Checks

- Look for duplicate transaction rows.
- Identify missing values in important fields.
- Check for inconsistent spaces or category/segment casing.
- Confirm that negative profit values are retained for loss analysis.
- Compare sales and profit totals before and after cleaning.

The repeatable cleaning process is implemented in `scripts/clean_data.py`. Do not claim a cleaning result or percentage improvement unless it has been measured and recorded.

## Workbook

If an Excel workbook is created, save it in this folder and document the actual formulas, checks, and transformations used.
