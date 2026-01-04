from apscheduler.schedulers.background import BackgroundScheduler
from config import PENSION_FUNDS
from web_scraper import SmartScraper
from pdf_extractor import UniversalParser
from database import DatabaseManager
import time

def run_pipeline():
    print("🚀 Starting Pension Data Pipeline...")
    db = DatabaseManager()
    parser = UniversalParser()
    
    for ticker, meta in PENSION_FUNDS.items():
        # 1. Download
        file_path = SmartScraper.fetch_latest_report(ticker, meta['url'])
        
        if file_path:
            # 2. Parse
            df = parser.extract_pe_data(file_path)
            
            if not df.empty:
                # 3. Save
                db.insert_holdings(ticker, df, file_path)
            else:
                print(f"⚠️ No data extracted for {ticker}")
        
        time.sleep(2) # Be polite to servers

if __name__ == "__main__":
    # Manual run for testing
    run_pipeline()