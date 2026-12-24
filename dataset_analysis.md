### Dataset Analysis — Retail Sales Performance

## 1. Project Overview

This project analyses retail sales data to understand sales, profitability, customer segments, product categories, regional performance, and possible business issues.

## 2. Dataset Overview

Initial dimensions: 9,994 rows × 13 columns
After current cleaning: 9,990 rows
Columns: [Ship Mode, Segment, Country, City, State, Postal Code, Region, Category, Sub-Category, Sales, Quantity, Discount, Profit].
Data types: 8 string, 2 integer, 3 float columns.

The dataset contains retail transaction records from the United States.

## 3. Data Quality and Cleaning

Missing Values
No missing values were found in any of the 13 columns.

Duplicate Records
Initial duplicate count: 17.

Four duplicate rows were removed using their original indices.
Current dataset size: 9,990 rows.

Note: The duplicate check reported 17, but only four rows were removed. The remaining duplicates need to be investigated.

Categorical Inspection

Unique values found:
- Ship Mode: 4
- Segment: 3
- Region: 4
- Category: 3
- Sub-Category: 17
- Country: 1

No categorical values were modified.

Numerical Validation
Checked - Sales, Quantity, Discount, Profit, and Postal Code for zero, negative, and positive values.

Column  |  Zero  |  Less than or equal to zero  |  Greater than zero

Sales  |  0  |  0  |  9,990

Quantity  |  0  |  0  |  9,990

Discount  |  4,796  |  4,796  |  5,194

Profit  |  65  |  1,935  |  8,055

Postal Code  |  0  |  0  |  9,990

Negative and zero Profit values are retained because they represent business outcomes. Zero Discount is also valid.

## 4. Profit/Loss Classification

Created a new Profit/Loss column using NumPy conditions:

Loss: Profit below zero.
No Profit: Profit equal to zero.
Profit: Profit above zero.

Based on the numerical validation:

Profitable records: 8,055
Zero-profit records: 65
Loss-making records: 1,870

## 5. Geographic Analysis

All records belong to the United States.
Top 5 Cities by Record Frequency
- New York City — 915
- Los Angeles — 747
- Philadelphia — 536
- San Francisco — 509
- Seattle — 428

Top 5 States by Record Frequency
- California — 2,000
- New York — 1,128
- Texas — 985
- Pennsylvania — 586
- Washington — 506

Created horizontal bar charts showing the top 20 cities and top 20 states by record frequency.
These frequencies represent dataset records, not unique stores, customers, or orders.

## 6. Dataset Limitations

The available dataset does not contain Order Date, Order ID, Customer ID, or Product ID. Therefore, time-based trends and unique customer/order-level analysis cannot be performed reliably.