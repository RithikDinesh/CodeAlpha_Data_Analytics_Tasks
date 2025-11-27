import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://indianexpress.com/section/india/"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}
PAGES = 5

articles = []

print(f"--- Starting Scraping ({PAGES} pages) ---")

for n in range(1, PAGES + 1):
    url = BASE_URL if n == 1 else f"{BASE_URL}page/{n}/"
    print(f"Scraping Page {n}...")
    
    try:
        r = requests.get(url, headers=HEADERS, timeout=10)
        r.raise_for_status()
    except Exception as e:
        print(f"Error on page {n}: {e}")
        continue

    s = BeautifulSoup(r.text, "html.parser")
    
    for h in s.find_all(["h2", "h3"]):
        a = h.find("a")
        if not a or not a.get("href"):
            continue
            
        link = a["href"].strip()
        title = a.get_text(strip=True)

        time_tag = h.find_next("time") 
        date_time = time_tag.get_text(strip=True) if time_tag else None

        p = h.find_next_sibling("p")
        summary = p.get_text(strip=True) if p else None

        articles.append({
            "Title": title, 
            "Link": link, 
            "Date": date_time, 
            "Summary": summary
        })
    time.sleep(1)

df = pd.DataFrame(articles)
df.to_csv("news.csv", index=False)

print(f"✅ FINISHED! {len(df)} articles saved to 'news.csv'")