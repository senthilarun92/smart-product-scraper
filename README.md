# Smart Product Scraper

A Python-based web scraping application that collects product information from Books to Scrape, cleans and processes the extracted data, exports it into CSV and Excel files, and stores it in a PostgreSQL database.

## Features

- Scrapes 1,000 book records from Books to Scrape.
- Automatically handles website pagination.
- Extracts book name, price, rating, availability, and product URL.
- Uses Requests and BeautifulSoup for web scraping.
- Cleans and validates data using Pandas.
- Removes duplicate product URLs.
- Exports processed data into CSV and Excel formats.
- Stores scraped records in PostgreSQL.
- Implements URL-based UPSERT operations to prevent duplicate records.
- Uses modular Python architecture.
- Maintains application logs for monitoring and debugging.
- Stores database credentials securely using environment variables.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | Sending HTTP requests |
| BeautifulSoup | HTML parsing and data extraction |
| Pandas | Data cleaning and processing |
| PostgreSQL | Database storage |
| pg8000 | PostgreSQL database connection |
| openpyxl | Excel file export |
| python-dotenv | Loading environment variables |
| Git | Version control |
| GitHub | Source code hosting |

## Project Architecture

```text
WebData_Intelligence/
│
├── collectors/
│   ├── books_scraper.py
│   ├── api_collector.py
│   └── selenium_scraper.py
│
├── config/
│   ├── logger.py
│   └── settings.py
│
├── database/
│   ├── db_connection.py
│   ├── db_operations.py
│   └── schema.sql
│
├── exports/
│   └── export_data.py
│
├── processing/
│   └── data_cleaner.py
│
├── logs/
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Project Workflow

1. **Data Collection:** Requests sends HTTP requests to Books to Scrape.
2. **HTML Parsing:** BeautifulSoup parses the HTML content.
3. **Data Extraction:** Product name, price, rating, availability, and URL are extracted.
4. **Pagination:** The scraper navigates through all available pages automatically.
5. **Data Cleaning:** Pandas removes duplicate URLs, handles missing values, and standardizes data.
6. **Data Export:** Cleaned data is exported into CSV and Excel files.
7. **Database Connection:** The application connects to PostgreSQL using credentials stored in environment variables.
8. **Database Storage:** UPSERT operations insert new products and update existing products based on product URL.
9. **Logging:** Application execution details and errors are recorded in the log file.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/senthilarun92/smart-product-scraper.git
cd smart-product-scraper
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## Database Configuration

### 1. Create PostgreSQL Database

Create a PostgreSQL database named:

```sql
CREATE DATABASE web_scraper_db;
```

### 2. Configure Environment Variables

Create a `.env` file in the project root directory.

Add the following configuration:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=web_scraper_db
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
```

Replace `your_postgresql_password` with your own PostgreSQL password.

**Security:** Never upload your `.env` file or database credentials to GitHub.

### 3. Create Database Table

Run the SQL statements in `database/schema.sql` to create the required database table.

## Running the Project

Execute the following command from the project root directory:

```bash
python main.py
```

The application will automatically:

- Scrape book information.
- Clean and process the extracted records.
- Generate CSV and Excel files.
- Connect to PostgreSQL.
- Insert new records or update existing records.
- Record execution details in the log file.

## Output Files

After successful execution, the following files are generated:

| File | Description |
|---|---|
| `exports/books_data.csv` | Scraped data in CSV format |
| `exports/books_data.xlsx` | Scraped data in Excel format |
| `logs/app.log` | Application execution logs |

## Database Design

The PostgreSQL database contains a `books` table with the following fields:

| Column | Description |
|---|---|
| id | Unique record identifier |
| name | Book title |
| price | Book price |
| rating | Book rating |
| availability | Stock availability |
| product_url | Unique product page URL |

## UPSERT Strategy

The project uses PostgreSQL UPSERT functionality with `ON CONFLICT`.

- If a product URL does not exist, a new record is inserted.
- If a product URL already exists, the existing record is updated.
- This prevents duplicate product URLs when the scraper runs repeatedly.
- Database transactions use commit and rollback for safer operations.

## Logging and Error Handling

The project uses Python's built-in logging module.

Application logs are stored in:

```text
logs/app.log
```

The logs record:

- Project execution started.
- Scraping completion.
- Data cleaning completion.
- Database connection status.
- Database UPSERT completion.
- Execution failures and error details.
- Database connection closure.

## Data Source

Practice website: https://books.toscrape.com/

This project uses Books to Scrape, a website created specifically for practicing web scraping.

## Future Improvements

- Implement API-based data collection.
- Add Selenium-based scraping for JavaScript-rendered websites.
- Add automated scheduling for periodic scraping.
- Implement retry mechanisms for failed HTTP requests.
- Add data visualization and analytics dashboards.

## Author

**M. Senthil Arun**

GitHub: https://github.com/senthilarun92

Project Repository: https://github.com/senthilarun92/smart-product-scraper