# Retail Sales & Performance Dashboard

**Project by:** Pavan Chaudhari  
**Tools:** Microsoft Excel, Power BI, Power Query, DAX  
**Project type:** Retail sales analysis and business intelligence

## Project Overview

This project analyzes transaction-level data from a multi-region retail business to understand revenue, profit, order trends, regional performance, and product profitability. The workflow keeps the original dataset separate from the cleaned dataset and documents the transformations used before the data is analyzed in Power BI.

The objective is to turn raw retail transactions into an interactive four-page dashboard that helps users explore business performance and identify areas that may need attention.

## Business Questions

- How much revenue and profit does the business generate?
- How do sales and revenue change over time?
- Which regions and states contribute the most to sales and profit?
- Which product categories and sub-categories perform well?
- Which transactions or product lines are loss-making?
- How do discounts relate to sales and profitability?

## Dashboard Plan

| Page | Purpose | Suggested visuals |
|---|---|---|
| Executive Overview | Monitor overall business performance | Revenue, profit, orders, units sold, profit margin KPI cards |
| Sales Trends | Understand performance over time | Monthly revenue trend, year/month filters, growth comparison |
| Regional Performance | Compare markets and locations | Sales and profit by region/state, regional comparison charts |
| Product Profitability | Evaluate product performance | Category and sub-category sales, profit, margin, loss-making items |

Use the slicers in the report to filter the analysis by relevant date, region, state, category, or segment fields available in the dataset.

## Tools & Skills

- **Microsoft Excel:** data inspection, cleaning, standardization, and validation.
- **Python (pandas):** repeatable data-cleaning workflow.
- **Power Query:** data preparation and transformation in Power BI.
- **Power BI:** interactive report pages, KPI cards, charts, and slicers.
- **DAX:** revenue, profit, order, margin, and time-intelligence measures.

## Repository Structure

```text
Retail-Sales-Performance-Dashboard/
├── data/
│   ├── indian_retail_sales_raw.csv
│   ├── retail_sales_clean.csv
│   └── README.md
├── excel/
│   └── README.md
├── powerbi/
│   ├── README.md
│   └── dax_measures.md
├── screenshots/
│   └── README.md
├── scripts/
│   └── clean_data.py
├── requirements.txt
└── README.md
```

## Run the Data-Cleaning Script

1. Clone or download this repository.
2. Open a terminal in the repository folder.
3. Install the required Python package:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Run the cleaning script:

   ```bash
   python scripts/clean_data.py
   ```

The script reads `data/indian_retail_sales_raw.csv` and generates:

- `data/retail_sales_clean.csv`
- `data/cleaning_summary.txt`

The cleaning workflow trims text fields, standardizes segment labels, handles blank state values, converts configured Excel serial date fields, converts numeric columns, and removes exact duplicate rows. Negative-profit records are retained because they may represent genuine losses.

## Build the Power BI Report

1. Run the cleaning script or use the supplied cleaned CSV.
2. In Power BI Desktop, select **Get Data → Text/CSV**.
3. Import `data/retail_sales_clean.csv`.
4. Confirm that date and numeric columns have the correct data types.
5. Add the DAX measures from [powerbi/dax_measures.md](powerbi/dax_measures.md).
6. Create the four report pages described above.
7. Validate totals against the cleaned data before publishing screenshots or reporting results.

## Data Source & Attribution

The dataset used for this learning project is based on the public **Indian Retail Sales Dashboard** repository by [Anoop72](https://github.com/Anoop72/indian-retail-sales-dashboard).

- [Original repository](https://github.com/Anoop72/indian-retail-sales-dashboard)
- [Original dataset file](https://github.com/Anoop72/indian-retail-sales-dashboard/blob/main/indian_retail_sales_raw.csv)

The dataset is reused with attribution. The data-preparation script, DAX documentation, report layout, analysis, and project write-up in this repository are maintained separately. The original creator's Power BI report is not being presented as this project's work. Check the source repository's license and usage terms before redistribution or commercial use.

## Project Deliverables

- [x] Raw dataset included with source attribution
- [x] Cleaned dataset included
- [x] Python cleaning script included
- [x] Power BI DAX measures documented
- [ ] Final Power BI `.pbix` file added to `powerbi/`
- [ ] Genuine screenshots of all four report pages added to `screenshots/`
- [ ] Final KPI values and business findings documented after validation

No KPI values or business results are claimed here until they have been checked against the final report and dataset.

## Author

**Pavan Chaudhari**  
GitHub: [@pavanmchaudhari06](https://github.com/pavanmchaudhari06)
