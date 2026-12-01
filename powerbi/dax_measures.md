# Power BI DAX Measures

Create a table named **Retail Sales** by importing `data/retail_sales_clean.csv`. The measures below assume the imported column names remain unchanged.

## Core KPIs

```dax
Total Revenue = SUM('Retail Sales'[Sales])

Total Profit = SUM('Retail Sales'[Profit])

Total Orders = DISTINCTCOUNT('Retail Sales'[Order ID])

Units Sold = SUM('Retail Sales'[Quantity])

Average Order Value = DIVIDE([Total Revenue], [Total Orders], 0)

Profit Margin % = DIVIDE([Total Profit], [Total Revenue], 0)

Average Discount % = AVERAGE('Retail Sales'[Discount])
```

## Date table

Create this calculated table after confirming that `Order Date` is typed as Date:

```dax
Dim Date =
ADDCOLUMNS(
    CALENDAR(
        MIN('Retail Sales'[Order Date]),
        MAX('Retail Sales'[Order Date])
    ),
    "Year", YEAR([Date]),
    "Month Number", MONTH([Date]),
    "Month", FORMAT([Date], "MMM"),
    "Year Month", FORMAT([Date], "YYYY-MM"),
    "Quarter", "Q" & FORMAT([Date], "Q")
)
```

Create a one-to-many relationship from `Dim Date[Date]` to `Retail Sales[Order Date]`. Sort `Dim Date[Month]` by `Dim Date[Month Number]`.

## Time intelligence

```dax
Revenue Previous Year =
CALCULATE(
    [Total Revenue],
    SAMEPERIODLASTYEAR('Dim Date'[Date])
)

Revenue YoY Change =
[Total Revenue] - [Revenue Previous Year]

Revenue YoY Growth % =
DIVIDE([Revenue YoY Change], [Revenue Previous Year], 0)

Monthly Revenue =
[Total Revenue]

Loss-Making Orders =
CALCULATE(
    DISTINCTCOUNT('Retail Sales'[Order ID]),
    'Retail Sales'[Profit] < 0
)
```

## Suggested visuals

- Executive Overview: Total Revenue, Total Profit, Total Orders, Profit Margin %.
- Sales Trends: Monthly Revenue by Dim Date[Year Month], with Year and Month slicers.
- Regional Performance: Total Revenue and Total Profit by State and Region.
- Product Profitability: Total Revenue, Total Profit, and Profit Margin % by Category of Goods, Sub-Category, and Product Name.

Validate all figures against the cleaned dataset before publishing dashboard screenshots or quoting results on a resume.
