#  Automated News Scraper (The Indian Express)

###  Project Overview
This project involves building a robust web scraper to automate the collection of news articles. The script extracts the latest headlines, publication dates, summaries, and article links from **The Indian Express ('India' Section)** to create a structured dataset for analysis.

###  Features
*   **Multi-Page Extraction:** Automated logic to iterate through multiple pages of the news website (Pagination Handling).
*   **Ethical Scraping:** Implemented `time.sleep()` delays to respect server load and prevent IP blocking.
*   **Robust Error Handling:** Uses `try-except` blocks to manage connection timeouts or missing HTML tags without crashing the script.
*   **Structured Output:** Automatically organizes unstructured HTML data into a clean CSV format using Pandas.

###  Technologies Used
*   **Python**
*   **BeautifulSoup (bs4):** For parsing HTML and navigating the DOM tree.
*   **Requests:** For sending HTTP GET requests to fetch web pages.
*   **Pandas:** For data formatting and CSV export.

###  Data Extracted
The script scrapes the following fields for each article:
1.  **Headline:** The main title of the news piece.
2.  **Date & Time:** Publication timestamp.
3.  **Summary:** A brief description or sub-heading of the article.
4.  **URL:** Direct link to the full news story.

###  How to Run

1.  **Prerequisites:** Install the required Python libraries:
    ```bash
    pip install requests beautifulsoup4 pandas
    ```

2.  **Execution:** Run the script using the following command:
    ```bash
    python news_scraper.py
    ```

3.  **Output:** 
    *   The script will print the scraping progress to the console (e.g., *"Scraping Page 1..."*).
    *   Upon completion, a file named **`news.csv`** will be generated in the same directory.
