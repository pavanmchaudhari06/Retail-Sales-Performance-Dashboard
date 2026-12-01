# Power BI Report

This folder contains the documentation and DAX measures for the Retail Sales & Performance Dashboard.

## Import the Data

1. Open Power BI Desktop.
2. Select **Get Data → Text/CSV**.
3. Import `data/retail_sales_clean.csv` from the repository.
4. Rename the imported table to **Retail Sales**.
5. Check data types, especially `Order Date`, `Sales`, `Profit`, `Quantity`, and `Discount`.

## Create the Report Pages

1. **Executive Overview** — revenue, profit, orders, units sold, and profit margin.
2. **Sales Trends** — monthly revenue and year-over-year performance.
3. **Regional Performance** — compare revenue and profit across regions and states.
4. **Product Profitability** — compare product categories, sub-categories, and products.

Use relevant slicers to make the report interactive. Keep titles, number formats, and date sorting consistent across pages.

## DAX Measures

See [dax_measures.md](dax_measures.md) for core KPI measures, a date table, and time-intelligence calculations.

## Validation Checklist

- Confirm the imported row count matches the cleaned CSV.
- Check that revenue and profit totals match the source data.
- Confirm that the date table has an active relationship to the sales table.
- Sort month labels by month number.
- Test every slicer on all relevant visuals.
- Check that blank or invalid values do not distort the KPIs.
- Validate all displayed figures before documenting findings.

## Report File

Save the finished report as `Retail_Sales_Performance_Dashboard.pbix` in this folder. Only add the file after confirming that it opens correctly and refreshes using the repository's data path.
