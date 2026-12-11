# Ecommerce Marketplace Analysis

## 1. Project Overview

Ecommerce Marketplace Analysis is a Python-based data analysis project. It collects product information from an e-commerce website, cleans the data, analyses product prices, stores the data in an SQLite database, and generates interactive visualizations and an HTML report.

The project helps understand product prices, price changes, product availability, and price trends over time.

## 2. Project Objectives

- Collect product data using web scraping.
- Clean and standardize product data.
- Store product and price history data in an SQLite database.
- Perform SQL queries for data analysis.
- Analyse product price changes over time.
- Create interactive charts using Plotly.
- Generate insights and an HTML report.

## 3. Website Source

Practice website used for web scraping:

https://scrapifydatalabs.com/playground/static-products

The website provided 16 product records for this project.

**Note:** The 14-day price history used for analysis is simulated from the collected product snapshot. It is not 14 days of actual live website history.

## 4. Technologies Used

- Python
- Pandas
- NumPy
- Requests
- BeautifulSoup
- SQLite
- SQL
- Plotly
- Matplotlib
- VS Code

## 5. Project Structure

```text
Ecommerce_Marketplace_Analysis/
│
├── data/
│   ├── raw/
│   │   └── products_raw.csv
│   │
│   └── processed/
│       └── products_clean.csv
│
├── reports/
│   ├── charts/
│   └── insights/
│
├── src/
│   ├── scraper.py
│   ├── cleaning.py
│   ├── analysis.py
│   └── visualization.py
│
├── standardise.py
├── test_standardise.py
├── db_tools.py
├── build_db.py
├── day1_check.py
├── sql_practice.py
├── charts.py
├── try_charts.py
├── insights.py
├── make_report.py
├── main.py
├── prices.db
├── takeaways.txt
├── report.html
├── summary.txt
├── facts.json
├── chart1_trend.html
├── chart2_index.html
├── chart3_movers.html
├── chart4_activity.html
├── final_project_report.md
├── requirements.txt
└── README.md
```

## 6. Data Collection – Web Scraping

Product information was collected from the practice e-commerce website using Python Requests and BeautifulSoup.

The scraper collected the following columns:

- product_id
- title
- price
- rating
- category
- stock
- scraped_at

The collected data was saved in:

`data/raw/products_raw.csv`

Total products collected: **16**

## 7. Data Cleaning

The raw product data was cleaned using Pandas.

Cleaning activities included:

- Removing unnecessary spaces.
- Converting product prices into numeric values.
- Converting ratings into numeric values.
- Standardizing stock availability.
- Checking missing and duplicate values.

The cleaned data was saved in:

`data/processed/products_clean.csv`

Final cleaned dataset: **16 rows and 7 columns.**

## 8. Data Analysis

Data analysis was performed using Pandas and NumPy.

The analysis included:

- Average product price.
- Minimum and maximum prices.
- Average product rating.
- Product count by category.
- Stock availability.
- Relationship between price and rating.

## 9. Key Findings

Based on the cleaned product dataset:

- Total products: 16
- Average price: $245.20
- Minimum price: $24.50
- Maximum price: $1,099.00
- Average rating: 4.42
- Products in stock: 13
- Products out of stock: 3
- In-stock percentage: 81.25%
- Out-of-stock percentage: 18.75%
- Price and rating correlation: approximately 0.581

## 10. Initial Data Visualization

Matplotlib was used to create the following charts:

1. Products by Category
2. Average Price by Category
3. Average Rating by Category
4. Stock Availability
5. Price vs Rating

Charts were saved in:

`reports/charts/`

## 11. Data Standardization

The `standardise.py` script converts the cleaned product data into a common format.

The original product columns are mapped into the following standardized columns:

| Standardized column | Original column | Description |
|---|---|---|
| source | Website name | Website/source name |
| product_name | title | Product name |
| price | price | Product price |
| rating | rating | Product rating |
| in_stock | stock | Stock availability |
| scraped_date | scraped_at | Collection date |

The project currently uses one source: **ecommerce**.

The standardized data is used for database storage and price analysis.

The script also generates a simulated 14-day price history for analysis.

## 12. Database Management

SQLite was used to store standardized product information and price history.

The `build_db.py` script creates the database named:

`prices.db`

The database contains three tables:

- `sources` – Stores website/source information.
- `products` – Stores product details.
- `price_history` – Stores product prices over time.

**Database table details:**

| Table | Purpose |
|---|---|
| sources | Stores source information. The primary key identifies each source. |
| products | Stores product details and links to the source using a foreign key. |
| price_history | Stores product prices over time and links to products using a foreign key. |

Database verification results:

| Table | Records |
|---|---:|
| sources | 1 |
| products | 16 |
| price_history | 224 |

Total history: **224 records across 14 days.**

## 13. SQL Analysis

SQL queries were executed using `sql_practice.py`.

The queries included:

- Listing available sources.
- Finding the latest product prices.
- Checking individual product price history.
- Calculating daily average prices.
- Identifying products with the biggest price drops.
- Checking new products.
- Finding out-of-stock products.
- Finding the cheapest products.
- Checking significant price increases.

The SQL analysis helped identify product price movements and stock information.

## 14. Price History Analysis

The project analyses product prices across a 14-day period:

**20 November 2026 to 3 December 2026.**

The simulated history contains 16 products and 224 price records.

The analysis identifies:

- Price drops.
- Price increases.
- New products.
- Removed products.
- Daily price changes.

The simulated history is used for practicing price tracking and comparison.

## 15. Interactive Price Visualizations

Plotly was used to create four interactive charts.

**Chart 1: Product Price Trend**

Shows product price movement over time with a moving average.

**Chart 2: Price Index by Website**

Shows average price movement over time. The first day is set to an index value of 100. Since this project currently uses one website, the chart displays the ecommerce source.

**Chart 3: Biggest Price Changes**

Displays the products with the biggest price drops and increases. Green represents price drops and red represents price rises.

**Chart 4: Daily Price Changes**

Shows how many product prices changed each day.

The charts are also saved as individual HTML files.

### Chart Takeaways

1. **Product Price Trend:**

   AetherController Elite price decreased by 26.8% from $81.90 to $59.99 over 14 days.

2. **Price Index by Website:**

   The price index starts at 100 and tracks the average price movement of ecommerce products.

3. **Biggest Price Changes:**

   AetherController Elite had the biggest price drop of 26.8%, and no product had a price rise of 10% or more.

4. **Daily Price Changes:**

   The chart shows the number of products whose prices changed each day.

## 16. Price Insights

The `insights.py` script calculates price-related facts and generates summary sentences.

Verified results for the 14-day period:

- Products tracked: 16
- Average price: $245.20
- Products with a price drop of 10% or more: 1
- Products with a price rise of 10% or more: 0
- New products: 0
- Removed products: 0

**Biggest price drop:**

- Product: AetherController Elite
- Previous price: $81.90
- Latest price: $59.99
- Price decrease: 26.8%

## 17. Final HTML Report

The `make_report.py` script generates the final HTML report.

The report contains:

- Report generation date.
- Price analysis summary.
- Product price trend chart.
- Price index chart.
- Biggest price changes chart.
- Daily price changes chart.

Generated output files:

- `report.html`
- `summary.txt`
- `facts.json`

The HTML report can be opened in a web browser. An internet connection is required to load the Plotly charts from the CDN.

## 18. Problems and Solutions

**Problem 1: Price conversion error**

Some price values contained unwanted characters.

**Solution:** Cleaned the price text before converting it into numeric values.

**Problem 2: HTML parser issue**

BeautifulSoup could not find the requested parser.

**Solution:** Installed the required parser library and used the lxml parser.

**Problem 3: Data standardization**

Product data needed a common structure.

**Solution:** Created `standardise.py` to convert the cleaned data into a standard format.

**Problem 4: Database storage**

Product data needed to be stored and queried.

**Solution:** Created an SQLite database with sources, products, and price_history tables.

## 19. How to Run the Project

Open the project folder in VS Code.

Install the required packages:

```bash
py -m pip install -r requirements.txt
```

Run the initial project pipeline:

```bash
py main.py
```

Build the SQLite database:

```bash
py build_db.py
```

Run the Day 1 verification:

```bash
py day1_check.py
```

Run SQL practice queries:

```bash
py sql_practice.py
```

Generate the final HTML report:

```bash
py make_report.py
```

Open the report in the default browser:

```powershell
start .\report.html
```

## 20. Conclusion

This project provided practical experience in Python programming, web scraping, data cleaning, data standardization, SQLite database management, SQL queries, data analysis, and interactive visualization.

It demonstrates how e-commerce product data can be collected, processed, analysed, and presented through an HTML report.

The project also provides practice in tracking product price changes and generating useful data insights.