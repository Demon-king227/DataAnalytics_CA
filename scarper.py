import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urlparse

def scrape_headlines(target_url):
    # URL
    parsed = urlparse(target_url)
    if not all([parsed.scheme, parsed.netloc]):
        print("Error: Invalid URL. Please include http:// or https://")
        return

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        #Requestpage
        response = requests.get(target_url, headers=headers, timeout=10)
        response.raise_for_status() # Check for errors
        
        soup = BeautifulSoup(response.text, 'html.parser')

        #Extract headlin
        headlines = soup.find_all(['h1', 'h2', 'h3'])
        data = [{'Headline': h.get_text(strip=True)} for h in headlines if len(h.get_text(strip=True)) > 10]

        #Exprt
        df = pd.DataFrame(data)
        df.to_csv('scraped_data.csv', index=False)
        print(f"Success! Scraped {len(df)} headlines to 'scraped_data.csv'")

    except Exception as e:
        print(f"An error occurred: {e}")

#  input 
user_url = input("Enter the full URL of the website you want to scrape: ")
scrape_headlines(user_url)