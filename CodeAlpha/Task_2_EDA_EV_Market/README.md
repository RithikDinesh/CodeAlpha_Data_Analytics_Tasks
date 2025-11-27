# Electric Vehicle Market Analysis (EDA)

###  Project Overview
This project performs **Exploratory Data Analysis (EDA)** on the Indian Electric Vehicle (EV) market. The script processes raw sales data to visualize adoption trends, identify leading states, and detect market anomalies using Python.

###  Features
*   **Smart Column Detection:** Automatically identifies 'State', 'Year', and 'Sales' columns, making the script adaptable to slightly different dataset formats.
*   **Robust Data Cleaning:** 
    *   Handles string formatting issues (e.g., converting "1,200" to `1200`).
    *   Removes null values and filters out invalid years.
*   **Advanced Visualization:** Generates a professional 4-panel dashboard using `Matplotlib` and `Seaborn`.
*   **Anomaly Detection:** Uses Log-Scale Box Plots to visualize sales distribution across states with vast volume differences.

###  Visualizations Generated
The script produces a dashboard containing:
1.  **Top 10 States by Volume:** A Bar Chart identifying the market leaders (e.g., Maharashtra, Karnataka).
2.  **National Growth Trend:** A Line Chart showing the Year-on-Year exponential growth of EVs in India.
3.  **State Performance Comparison:** A Multi-Line chart comparing the growth trajectories of the top 5 states.
4.  **Sales Distribution (Box Plot):** A statistical view to identify outliers and the spread of sales data.

###  Technologies Used
*   **Python**
*   **Pandas** (Data Manipulation)
*   **Matplotlib & Seaborn** (Data Visualization)

###  How to Run

1.  **Prerequisites:** Ensure you have Python installed. Install the required libraries:
    ```bash
    pip install pandas matplotlib seaborn
    ```

2.  **Dataset:** Place your dataset file named `EV_Dataset.csv` in the same directory as the script.

3.  **Execution:** Run the script using the following command:
    ```bash
    python ev_market_analysis.py
    ```

4.  **Output:** The script will display the interactive dashboard window and print key insights (Leading State) to the console.

###  Dataset Info
The analysis is based on the **EV Sales by State** dataset (Source: data.gov.in / Kaggle), which tracks the number of electric vehicles registered across various Indian states and union territories over time.
