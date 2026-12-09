# Smart Product Scraper – Web Data Intelligence

A modular Python-based web scraping and data processing application that integrates multiple data collection techniques, REST APIs, browser automation, data cleaning, numerical analysis, and PostgreSQL database operations.

This project demonstrates practical implementation of Requests, BeautifulSoup, Selenium, Scrapy, Pandas, NumPy, XPath, JSON, CSV, Excel, and PostgreSQL through a menu-driven Python application.

**Author:** M. Senthil Arun

**GitHub:** [senthilarun92](https://github.com/senthilarun92)

**Project Repository:** [Smart Product Scraper](https://github.com/senthilarun92/smart-product-scraper)

---

## 1. Project Overview

Web Data Intelligence is a Python-based data collection and processing application developed to demonstrate real-world web scraping and data engineering workflows.

The application collects book information from Books to Scrape, retrieves structured information from REST APIs, automates browser-based extraction, performs numerical analysis, and stores product information in PostgreSQL.

It provides six menu-driven operations, allowing users to execute different data collection and processing workflows independently.

## 2. Key Features

- **Web Scraping:** Extracts product information using Requests and BeautifulSoup.
- **Pagination Handling:** Automatically navigates through 50 pages of book listings.
- **Data Cleaning:** Uses Pandas to clean, validate, and remove duplicate records.
- **Database Integration:** Stores structured book information in PostgreSQL.
- **UPSERT Operations:** Inserts new records and updates existing records using product URLs.
- **REST API Integration:** Retrieves 100 records from JSONPlaceholder.
- **JSON Processing:** Parses and processes API responses.
- **Browser Automation:** Uses Selenium with headless Chrome.
- **CSS Selectors and XPath:** Extracts information using browser element locators.
- **Numerical Analysis:** Uses NumPy to calculate descriptive statistics.
- **Scrapy Crawling:** Implements a dedicated Scrapy spider with automatic pagination.
- **Multiple Export Formats:** Generates CSV, Excel, and JSON files.
- **Logging and Error Handling:** Records application execution details and failures.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Requests | HTTP requests |
| BeautifulSoup | HTML parsing and extraction |
| Selenium | Browser automation |
| Scrapy | Web crawling framework |
| CSS Selectors | HTML element selection |
| XPath | Element navigation and extraction |
| Pandas | Data cleaning and processing |
| NumPy | Numerical analysis |
| PostgreSQL | Relational database |
| pg8000 | PostgreSQL connectivity |
| Psycopg | PostgreSQL Python driver dependency |
| OpenPyXL | Excel file generation |
| JSON | Structured data exchange |
| python-dotenv | Environment variable management |
| Git | Version control |
| GitHub | Source code hosting |

## 4. Project Architecture

```text
WebData_Intelligence/
│
├── collectors/
│   ├── __init__.py
│   ├── books_scraper.py
│   ├── api_collector.py
│   └── selenium_scraper.py
│
├── config/
│   ├── logger.py
│   └── settings.py
│
├── database/
│   ├── __init__.py
│   ├── db_connection.py
│   ├── db_operations.py
│   ├── insert_data.py
│   └── schema.sql
│
├── exports/
│   ├── export_data.py
│   ├── api_export.py
│   └── selenium_export.py
│
├── processing/
│   ├── __init__.py
│   ├── data_cleaner.py
│   ├── api_cleaner.py
│   ├── numpy_analysis.py
│   └── xpath_practice.py
│
├── scrapy_spiders/
│   └── books_spider.py
│
├── logs/
│
├── main.py
├── requirements.txt
├── requirements_wsl.txt
├── .env
├── .gitignore
└── README.md
```

## 5. Application Menu

The application provides six independent operations through a command-line menu.

| Option | Workflow | Description |
|---|---|---|
| 1 | Requests + BeautifulSoup + PostgreSQL | Scrapes, cleans, exports, and stores book data |
| 2 | API + JSON + CSV/Excel | Retrieves and exports REST API data |
| 3 | Selenium + XPath + CSV/Excel | Automates browser-based book extraction |
| 4 | NumPy Price Analysis | Calculates statistical measures of book prices |
| 5 | Scrapy + JSON Export | Crawls book pages and exports structured JSON |
| 6 | Exit | Closes the application |

## 6. Detailed Project Workflows

### 6.1 Requests + BeautifulSoup + PostgreSQL

This workflow collects book information and stores the processed records in PostgreSQL.

**Process:**

1. Sends HTTP requests to Books to Scrape.
2. Parses HTML using BeautifulSoup.
3. Extracts book title, price, rating, availability, and product URL.
4. Navigates through all available pages.
5. Collects 1,000 book records.
6. Cleans and validates records using Pandas.
7. Exports cleaned data into CSV and Excel formats.
8. Connects to PostgreSQL.
9. Inserts new records or updates existing records using UPSERT operations.

**Verified result:** 1,000 books scraped and stored in PostgreSQL.

### 6.2 REST API + JSON + CSV/Excel

This workflow demonstrates retrieving and processing structured data from an external REST API.

**Process:**

1. Sends an HTTP request to JSONPlaceholder.
2. Retrieves the API response.
3. Parses the response using JSON.
4. Converts the records into a structured dataset.
5. Cleans data using Pandas.
6. Exports the processed records into CSV and Excel files.

**API Endpoint:**

https://jsonplaceholder.typicode.com/posts

**Verified result:** 100 API records retrieved and exported.

### 6.3 Selenium + XPath + CSV/Excel

This workflow demonstrates automated browser-based web scraping.

**Process:**

1. Launches a headless Chrome browser.
2. Opens the Books to Scrape website.
3. Locates HTML elements using CSS selectors and XPath.
4. Extracts product information.
5. Navigates through all available pages.
6. Exports the extracted information into CSV and Excel files.

**Verified result:** 1,000 books extracted across 50 pages.

### 6.4 NumPy Price Analysis

This workflow performs numerical analysis on book prices collected using Selenium.

**Metrics calculated:**

- Total number of books
- Average price
- Minimum price
- Maximum price
- Median price
- Sum of all prices

**Verified results:**

| Metric | Result |
|---|---:|
| Total Books | 1,000 |
| Average Price | £35.07 |
| Minimum Price | £10.00 |
| Maximum Price | £59.99 |
| Median Price | £35.98 |
| Total Price | £35,070.35 |

### 6.5 Scrapy Web Crawling + JSON Export

This workflow uses the Scrapy framework to crawl product information across multiple pages.

**Process:**

1. Starts the dedicated Scrapy spider.
2. Sends requests to the book listing pages.
3. Extracts product information using Scrapy selectors.
4. Follows pagination automatically.
5. Cleans rating and availability fields.
6. Collects structured book records.
7. Exports the results into JSON format.

**Extracted fields:**

- Book name
- Price
- Rating
- Availability
- Product URL

**Verified result:**

- 1,000 book records collected.
- 50 successful HTTP requests.
- All extracted records exported into JSON.
- Rating and availability values cleaned successfully.

## 7. Installation and Setup

### Prerequisites

- Python 3.10 or compatible Python environment
- pip package manager
- Git
- PostgreSQL
- Google Chrome for Selenium
- Compatible ChromeDriver setup, if required

### Step 1: Clone the Repository

```bash
git clone https://github.com/senthilarun92/smart-product-scraper.git

cd smart-product-scraper
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / WSL:**

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

**General Python environment:**

```bash
python -m pip install -r requirements.txt
```

**WSL Python 3.14 environment:**

```bash
python -m pip install -r requirements_wsl.txt
```

The WSL requirements file uses a compatible NumPy version for the tested Python 3.14 environment.

## 8. PostgreSQL Configuration

### Step 1: Create the Database

Open PostgreSQL and execute:

```sql
CREATE DATABASE web_scraper_db;
```

### Step 2: Configure Environment Variables

Create a `.env` file in the project root directory.

Add the following configuration:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=web_scraper_db
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
```

Replace the example password with your actual PostgreSQL password.

### Step 3: Create the Database Table

Execute the SQL statements available in:

```text
database/schema.sql
```

The application uses these database settings to establish a PostgreSQL connection.

**Security:** Never upload your `.env` file or database credentials to GitHub.

## 9. Running the Application

Navigate to the project root directory and execute:

```bash
python main.py
```

The application displays a six-option menu.

Select the workflow you want to execute.

**Important:**

- PostgreSQL must be configured before running option 1.
- Selenium requires a working Chrome browser setup.
- Scrapy must be installed in the active Python environment before running option 5.

## 10. Generated Output Files

The application generates different output files based on the selected workflow.

| File | Description |
|---|---|
| `exports/books_data.csv` | Cleaned book dataset |
| `exports/books_data.xlsx` | Book dataset in Excel format |
| `exports/api_posts.csv` | API records in CSV format |
| `exports/api_posts.xlsx` | API records in Excel format |
| `exports/selenium_books.csv` | Selenium extracted records in CSV |
| `exports/selenium_books.xlsx` | Selenium extracted records in Excel |
| `exports/scrapy_books.json` | Scrapy extracted records in JSON |
| `logs/app.log` | Application execution logs |

These files are generated when their respective workflows are executed.

## 11. Database Design

The PostgreSQL database contains a `books` table.

| Column | Description |
|---|---|
| id | Unique record identifier |
| name | Book title |
| price | Book price |
| rating | Book rating |
| availability | Stock availability |
| product_url | Unique product page URL |

### UPSERT Strategy

The project uses PostgreSQL `ON CONFLICT` functionality.

- If a product URL does not exist, a new record is inserted.
- If a product URL already exists, the existing record is updated.
- This prevents duplicate product URLs when the scraper runs repeatedly.
- Database operations use transaction handling.

## 12. Logging and Error Handling

The project uses Python's built-in logging module.

Application logs are stored in:

```text
logs/app.log
```

The logs record:

- Workflow execution start and completion.
- Scraping and processing information.
- Database workflow information.
- Database connection closure.
- Execution failures and error details.

This supports monitoring, debugging, and troubleshooting.

## 13. Testing and Verified Results

The following workflows were successfully executed during development.

| Component | Verified Result |
|---|---|
| Requests + BeautifulSoup | 1,000 books scraped |
| Pandas Data Cleaning | 1,000 clean book records |
| PostgreSQL | 1,000 records inserted using UPSERT |
| REST API | 100 records retrieved and exported |
| Selenium | 1,000 books scraped |
| NumPy | Price statistics calculated for 1,000 books |
| Scrapy | 1,000 JSON records exported |

## 14. Data Sources

**Books to Scrape**

https://books.toscrape.com/

A practice website designed for learning and testing web scraping techniques.

**JSONPlaceholder**

https://jsonplaceholder.typicode.com/posts

A free fake REST API used for testing and development.

## 15. Future Enhancements

- Implement automated scheduling for periodic scraping.
- Integrate additional REST APIs.
- Develop a data visualization dashboard.
- Add automated unit and integration testing.
- Implement configurable scraping pipelines.
- Introduce database reporting and analytics.
- Expand the project with additional data sources.

## 16. Author

**M. Senthil Arun**

Computer Science Engineering

**GitHub:**
https://github.com/senthilarun92

**Project:**
https://github.com/senthilarun92/smart-product-scraper

---

*Built as a practical Python Web Scraping and Data Processing project.*
