# E-Commerce Marketplace – Final Project Report

## 1. Project Overview
This project collects product data from an e-commerce practice website using Python Web Scraping and performs data cleaning, analysis, and visualization.

## 2. Website Source
ShopForge Marketplace Practice Website

https://scrapifydatalabs.com/playground/static-products

## 3. Technologies Used
- Python
- Requests
- BeautifulSoup
- Pandas
- NumPy
- Matplotlib

## 4. Web Scraping
Product information was collected using Requests and BeautifulSoup.

Total products collected: **16**

Extracted fields:
- Product ID
- Product Name
- Price
- Rating
- Category
- Stock Availability
- Scraping Timestamp

## 5. Data Cleaning
The raw dataset was cleaned using Pandas.

- Removed unnecessary spaces
- Converted prices and ratings into numeric values
- Standardized stock values
- Checked missing values
- Checked duplicate product IDs

Final cleaned dataset: **16 rows and 7 columns**

## 6. Data Analysis Results

| Metric | Result |
|---|---:|
| Total Products | 16 |
| Average Price | $245.20 |
| Average Rating | 4.42 |
| Highest Price | $1,099.00 |
| Lowest Price | $24.50 |
| In Stock | 13 |
| Out of Stock | 3 |

## 7. Key Findings
- Computers category has the highest average price.
- Cameras category has the highest average rating.
- 81.25% of products are in stock.
- 18.75% of products are out of stock.
- Price and rating correlation is 0.581.

These findings are based only on the 16 collected products.

## 8. Data Visualization
Five charts were generated using Matplotlib:
1. Products by Category
2. Average Price by Category
3. Average Rating by Category
4. Stock Availability
5. Price vs Rating

## 9. Conclusion
This project provided practical experience in Python Web Scraping, Data Cleaning, Exploratory Data Analysis, and Data Visualization using e-commerce product data.