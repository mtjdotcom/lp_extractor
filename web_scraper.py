import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os
from config import DOWNLOAD_DIR

class SmartScraper:
    @staticmethod
    def fetch_latest_report(fund_ticker, base_url):
        """
        Smartly finds the most likely 'Private Equity' PDF on a landing page.
        """
        try:
            print(f"🔎 Scouting {fund_ticker} at {base_url}...")
            response = requests.get(base_url, timeout=15, headers={'User-Agent': 'Mozilla/5.0'})
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Keywords to prioritize PE reports
            keywords = ['private equity', 'pe performance', 'asset allocation', 'quarterly report']
            best_link = None
            
            for link in soup.find_all('a', href=True):
                href = link['href']
                text = link.get_text().lower()
                
                # Must be a PDF or Excel
                if not (href.lower().endswith('.pdf') or href.lower().endswith('.xlsx')):
                    continue
                    
                # Score the link relevance
                if any(k in text for k in keywords):
                    best_link = href
                    break # Take the first high-relevance match
            
            if best_link:
                full_url = urljoin(base_url, best_link)
                return SmartScraper._download_file(fund_ticker, full_url)
            
            print(f"⚠️ No obvious PE report found for {fund_ticker}")
            return None
            
        except Exception as e:
            print(f"❌ Error scraping {fund_ticker}: {e}")
            return None

    @staticmethod
    def _download_file(fund_ticker, url):
        local_filename = os.path.join(DOWNLOAD_DIR, f"{fund_ticker}_latest.pdf")
        with requests.get(url, stream=True) as r:
            r.raise_for_status()
            with open(local_filename, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
        print(f"⬇️ Downloaded: {local_filename}")
        return local_filename