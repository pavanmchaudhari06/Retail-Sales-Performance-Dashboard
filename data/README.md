# Data

## Source dataset

- File: `indian_retail_sales_raw.csv`
- Original source: [Anoop72 / indian-retail-sales-dashboard](https://github.com/Anoop72/indian-retail-sales-dashboard)
- Original file: [indian_retail_sales_raw.csv](https://github.com/Anoop72/indian-retail-sales-dashboard/blob/main/indian_retail_sales_raw.csv)
- Schema: 25 columns covering customer, order, date, product, location, sales, discount, quantity, and profit fields.
- Approximate size: 16.1k transaction records.

This dataset is reused for learning and portfolio analysis with source attribution. Check the original repository's license and usage terms before redistribution or commercial use. The source author's PBIX file is not included or represented as this project's work.

## Generate the cleaned dataset

From the repository root:

```bash
python -m pip install -r requirements.txt
python scripts/clean_data.py
```

The script creates `retail_sales_clean.csv` and `cleaning_summary.txt` in this folder. It removes exact duplicate rows, standardizes text fields, converts Excel serial dates, converts numeric columns, and retains negative-profit transactions for analysis.

Do not overwrite the raw source file. Keep raw and cleaned data separate.
