import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os
import urllib3
from config import DOWNLOAD_DIR

# Suppress SSL warnings for legacy government sites
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

class SmartScraper:
    @staticmethod
    def fetch_latest_report(fund_ticker, base_url):
        try:
            print(f"🔎 Scouting {fund_ticker} at {base_url}...")
            
            # Headers to look like a real browser (Chrome)
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8'
            }

            # verify=False fixes the SSL errors (e.g. West Virginia)
            response = requests.get(base_url, timeout=20, headers=headers, verify=False)
            
            if response.status_code != 200:
                print(f"   ⚠️ Connection failed: {response.status_code}")
                return None

            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Keywords to score links
            keywords = ['private equity', 'pe performance', 'asset allocation', 'holdings', 'quarterly report', 'investment report']
            best_link = None
            
            for link in soup.find_all('a', href=True):
                href = link['href']
                text = link.get_text().lower().strip()
                
                # Must be a PDF
                if not href.lower().endswith('.pdf'):
                    continue
                    
                # Score the link
                if any(k in text for k in keywords):
                    best_link = href
                    # If it says "Private Equity" explicitly, grab it immediately
                    if 'private equity' in text or 'pe ' in text:
                        break 
            
            if best_link:
                full_url = urljoin(base_url, best_link)
                return SmartScraper._download_file(fund_ticker, full_url, headers)
            
            print(f"   ⚠️ No obvious PE report found on landing page.")
            return None
            
        except Exception as e:
            print(f"   ❌ Scraper Error: {e}")
            return None

    @staticmethod
    def _download_file(fund_ticker, url, headers):
        local_filename = os.path.join(DOWNLOAD_DIR, f"{fund_ticker}_latest.pdf")
        try:
            with requests.get(url, stream=True, headers=headers, verify=False) as r:
                r.raise_for_status()
                with open(local_filename, 'wb') as f:
                    for chunk in r.iter_content(chunk_size=8192):
                        f.write(chunk)
            print(f"   ⬇️ Downloaded: {local_filename}")
            return local_filename
        except Exception as e:
            print(f"   ❌ Download failed: {e}")
            return None