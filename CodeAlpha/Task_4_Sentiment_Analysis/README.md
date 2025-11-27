#  YouTube Sentiment & Emotion Analysis

###  Project Overview
This project performs advanced **Sentiment Analysis** on social media data (YouTube Comments). 
Unlike standard analysis that only checks for Positive/Negative polarity, this script also performs **Emotion Detection** (Joy, Fear, Surprise) and **Feature-Based Analysis** (checking specific feedback on Camera, Battery, Price).

###  Features
*   **Live Data Extraction:** Uses `YoutubeCommentDownloader` to fetch real-time comments from tech review videos.
*   **Sentiment Classification:** Uses **NLTK VADER** (Valence Aware Dictionary and sEntiment Reasoner) to classify comments as Positive, Negative, or Neutral.
*   **Emotion Detection:** Uses **NRCLex** to detect deeper emotional triggers (e.g., Trust, Anticipation, Anger).
*   **Product Insights:** Filters comments by keywords (Price, Design, Battery) to provide actionable feedback for product development.

###  Visualizations Generated
1.  **Sentiment Distribution:** A Pie Chart showing the overall public opinion.
2.  **Emotional Triggers:** A Bar Chart showing the specific emotions felt by the audience.
3.  **Feature Feedback:** A Grouped Bar Chart showing sentiment specific to product features (e.g., "Are people happy about the Battery?").

###  Technologies Used
*   **Python**
*   **NLTK (VADER)** for Sentiment Analysis
*   **NRCLex** for Emotion Mining
*   **Pandas** & **Matplotlib** for Data Processing & Visualization

###  How to Run
1.  Install dependencies:
    ```bash
    pip install pandas matplotlib seaborn nltk nrclex youtube-comment-downloader
    ```
2.  Run the script:
    ```bash
    python sentiment_analysis.py
    ```
3.  The script will output a `sentiment_results.csv` file and display the analysis dashboard.
