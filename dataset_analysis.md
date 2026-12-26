### Retail Sales Performance Analysis — Dataset Analysis

## 1. Project Overview

This project analyses retail sales data to understand sales performance, profitability, product categories, geographical distribution, purchasing quantities, discounts, and regional business performance.

## 2. Dataset Overview

- **Dataset:** Sample Superstore
- **Original dimensions:** 9,994 rows × 13 columns
- **Rows after removing four records:** 9,990
- **Columns:** 13

### Columns

| Column | Description |
|---|---|
| Ship Mode | Shipping method |
| Segment | Customer segment |
| Country | Country |
| City | City |
| State | State |
| Postal Code | Postal code |
| Region | Geographical region |
| Category | Product category |
| Sub-Category | Product sub-category |
| Sales | Sales amount |
| Quantity | Number of units sold |
| Discount | Discount applied |
| Profit | Profit earned or loss incurred |

## 3. Data Cleaning and Validation

- Checked for missing values. No missing values were found.
- Identified 17 duplicate records.
- Removed four identified duplicate rows.
- Reset the index while preserving the original index in a separate column.
- Examined unique values and frequency distributions of categorical columns.
- Validated numerical columns for zero, negative, minimum, and maximum values.

**Note:** The duplicate investigation identified 17 duplicate records, but only four were removed. The remaining duplicates require investigation before the dataset can be considered fully deduplicated.

## 4. Numerical Data Validation

| Column | Values ≤ 0 | Zero values | Values > 0 |
|---|---:|---:|---:|
| Sales | 0 | 0 | 9,990 |
| Quantity | 0 | 0 | 9,990 |
| Discount | 4,796 | 4,796 | 5,194 |
| Profit | 1,935 | 65 | 8,055 |
| Postal Code | 0 | 0 | 9,990 |

Zero discounts are valid. Negative and zero profits represent business outcomes rather than necessarily indicating incorrect data.

### Profit Classification

| Status | Records |
|---|---:|
| Profit | 8,055 |
| Loss | 1,870 |
| No Profit | 65 |

Approximately **18.72%** of the records are loss-making.

## 5. Categorical Data Analysis

### Shipping Mode

| Shipping Mode | Records |
|---|---:|
| Standard Class | 5,965 |
| Second Class | 1,945 |
| First Class | 1,538 |
| Same Day | 542 |

Standard Class is the most frequently occurring shipping mode.

### Customer Segment

| Segment | Records |
|---|---:|
| Consumer | 5,190 |
| Corporate | 3,020 |
| Home Office | 1,780 |

Consumer is the most frequently occurring segment.

### Region

| Region | Records |
|---|---:|
| West | 3,202 |
| East | 2,846 |
| Central | 2,322 |
| South | 1,620 |

West has the highest number of records.

### Product Category

| Category | Records |
|---|---:|
| Office Supplies | 6,024 |
| Furniture | 2,119 |
| Technology | 1,847 |

Office Supplies is the most frequently occurring category.

The dataset contains 17 unique product sub-categories.

## 6. Geographical Analysis

- All 9,990 records belong to the United States.
- The dataset contains 531 unique cities and 49 unique states.
- The top 20 cities and states by record frequency were visualised using horizontal bar charts.

### Top 5 Cities

| City | Records |
|---|---:|
| New York City | 915 |
| Los Angeles | 747 |
| Philadelphia | 536 |
| San Francisco | 509 |
| Seattle | 428 |

### Top 5 States

| State | Records |
|---|---:|
| California | 2,000 |
| New York | 1,128 |
| Texas | 985 |
| Pennsylvania | 586 |
| Washington | 506 |

These counts represent dataset records, not necessarily the number of individual stores, customers, or orders.

## 7. Outlier Analysis

Box plots and skewness were used to investigate Sales and Profit.

| Measure | Sales | Profit |
|---|---:|---:|
| Mean | 229.88 | 28.66 |
| Median | 54.49 | 8.67 |
| Minimum | 0.444 | -6,599.978 |
| Maximum | 22,638.48 | 8,399.976 |
| Skewness | 12.97 | 7.56 |

Both variables are highly positively skewed.

The box plots indicate the presence of extreme values. These values were not removed because unusually large transactions or losses may be genuine business observations.

## 8. Quantity Distribution

Quantity distribution was examined using frequency counts, a bar chart, and a pie chart.

| Quantity | Frequency |
|---:|---:|
| 3 | 2,407 |
| 2 | 2,401 |
| 5 | 1,230 |
| 4 | 1,190 |
| 1 | 899 |
| 7 | 606 |
| 6 | 572 |
| 9 | 258 |
| 8 | 257 |
| 10 | 57 |
| 11 | 34 |
| 14 | 29 |
| 13 | 27 |
| 12 | 23 |

- Quantity 3 is the most frequent.
- Quantity 12 is the least frequent.
- Most records involve relatively small purchase quantities.

The bar chart includes all quantity values, while the pie chart displays only the ten most frequent values.

## 9. Discount Distribution

The dataset contains 12 unique discount levels.

| Discount | Frequency |
|---:|---:|
| 0% | 4,796 |
| 20% | 3,656 |
| 70% | 418 |
| 80% | 300 |
| 30% | 226 |
| 40% | 206 |
| 60% | 138 |
| 10% | 94 |
| 50% | 66 |
| 15% | 52 |
| 32% | 27 |
| 45% | 11 |

- Zero discount is the most common.
- 20% is the second most common discount.
- 45% is the least common discount.

The pie chart currently represents only the six most frequent discount levels.

## 10. Overall Business Performance

| Metric | Value |
|---|---:|
| Total Profit | 286,348.668 |
| Total Quantity Sold | 37,861 |
| Overall Profit Margin | 12.47% |
| Loss-making records | 18.72% |

The overall profit margin is calculated as:

**Profit Margin = (Total Profit / Total Sales) × 100**

Total Sales represents the total revenue generated by the records.

The difference between total Sales and total Profit represents implied costs, subject to the dataset's accounting definitions.

## 11. Category-wise Performance

Category-wise analysis uses aggregated Sales and Profit values.

- Total Sales and Profit are grouped by product category.
- Profit margin is calculated as total category Profit divided by total category Sales, multiplied by 100.
- Category-wise profit contribution is visualised using a pie chart.
- Revenue contribution is examined using aggregated Sales.

**Important:** The maximum or minimum individual Sales and Quantity values within a category cannot identify the category with the highest or lowest total Profit. Those conclusions require comparing aggregated Profit values directly.

## 12. Sub-Category Analysis

Sub-category analysis was performed to examine sales and profitability differences between individual product sub-categories.

The analysis includes:

- Identifying the sub-category with the highest individual Sales transaction.
- Identifying the sub-category with the highest individual Profit transaction.
- Identifying the sub-category containing the most negative individual Profit transaction.
- Calculating total Sales and Profit for each sub-category.
- Calculating sub-category profit margins.
- Comparing individual transaction extremes with aggregated performance.

### Profit Margin

Sub-category profit margin is calculated as:

**Sub-Category Profit Margin = (Total Sub-Category Profit / Total Sub-Category Sales) × 100**

The analysis identifies Tables as the sub-category with the lowest aggregated profit margin, according to the current calculation.

**Analytical distinction:** The sub-category with the highest individual Profit transaction is not necessarily the sub-category generating the highest total Profit. Copiers was identified through the maximum individual Profit value, so its overall profitability should be verified using aggregated Profit.

## 13. Regional Performance Analysis

Regional analysis examines Sales and Profit across the four regions: Central, East, South, and West.

The analysis includes:

- Identifying regions containing the highest individual Sales and Profit transactions.
- Identifying the region containing the most negative individual Profit transaction.
- Calculating total Sales and Profit for each region.
- Comparing regional profit margins.
- Visualising regional contributions to total Sales and Profit using pie charts.

### Regional Profit Margin

**Regional Profit Margin = (Total Regional Profit / Total Regional Sales) × 100**

The West region has the highest aggregated profit margin according to the current calculation.

**Important:** The region with the highest individual Sales or Profit transaction is not necessarily the region with the highest total Sales or Profit. Regional rankings should be based on grouped sums when comparing overall business performance.

## 14. Region-wise Category Analysis

Sales and Profit were grouped using both Region and Category.

This allows comparisons of product-category performance within each geographical region.

The analysis includes:

- Aggregating Sales for every Region–Category combination.
- Examining minimum individual Profit values for each combination.
- Comparing category-level sales patterns across regions.

The minimum Profit aggregation identifies the most negative individual transaction in each Region–Category combination. It does not identify the best-performing category by total Profit.

For a reliable comparison of regional product profitability, aggregated Profit should also be examined.

## 15. Visualisations Created

The project currently includes:

- City-wise record frequency bar chart.
- State-wise record frequency bar chart.
- Sales box plot.
- Profit box plot.
- Quantity distribution bar chart and pie chart.
- Discount distribution pie chart.
- Category-wise profit pie chart.
- Region-wise Sales pie chart.
- Region-wise Profit pie chart.

## 16. Limitations

- The dataset does not contain Order Date, Order ID, Customer ID, Product ID, or Product Name.
- Customer-level segmentation, customer retention, and time-series analysis cannot be performed with the available columns.
- Geographical frequencies represent records rather than unique customers or stores.
- Remaining duplicate records require investigation.
- Extreme values require business-context validation before removal.
- Discount and quantity pie charts currently show only selected frequency levels.
- Individual transaction extremes should not be confused with total group performance.

## 17. Conclusion

The analysis establishes the dataset's structure, data quality, numerical distributions, geographical patterns, quantity and discount frequencies, overall profitability, and category and regional performance.

Sub-category and regional comparisons provide a foundation for identifying differences in sales and profitability. Further verification of aggregated Profit and Sales rankings will help produce more reliable business recommendations.