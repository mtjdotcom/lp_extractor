import sqlite3
import pandas as pd
from datetime import datetime
from config import DB_PATH

class DatabaseManager:
    def __init__(self):
        # Allow multi-threaded access for Streamlit
        self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        self.init_db()

    def init_db(self):
        """Initialize schema with temporal decoupling"""
        c = self.conn.cursor()
        
        # Holdings Table: The core dataset
        c.execute('''CREATE TABLE IF NOT EXISTS holdings (
            id INTEGER PRIMARY KEY,
            fund_ticker TEXT,
            fund_name TEXT,
            manager_name TEXT,
            vintage_year INTEGER,
            commitment_amt REAL,
            market_value REAL,
            irr REAL,
            reporting_period_date DATE,
            ingestion_date DATE,
            source_file TEXT
        )''')
        
        self.conn.commit()

    def insert_holdings(self, ticker, df, source_file):
        """Bulk insert analyzed holdings"""
        # Add metadata columns
        df['fund_ticker'] = ticker
        df['ingestion_date'] = datetime.now().date()
        df['source_file'] = source_file
        
        # Default reporting date to 90 days prior if not found
        if 'reporting_period_date' not in df.columns:
            df['reporting_period_date'] = (datetime.now() - pd.Timedelta(days=90)).date()

        # Clean numeric columns before insert
        for col in ['irr', 'market_value', 'commitment_amt']:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

        # Map to DB schema
        # Note: We expect the parser to already have normalized headers (snake_case)
        # But we ensure mapping to our specific DB column names here just in case
        db_map = {
            'fund_name': 'manager_name', 
            'vintage': 'vintage_year',
            'commitment': 'commitment_amt',
            'market_value': 'market_value',
            'irr': 'irr'
        }
        df = df.rename(columns=db_map)
        
        # Insert only valid schema columns
        valid_cols = [c for c in df.columns if c in [
            'fund_ticker', 'manager_name', 'vintage_year', 'commitment_amt', 
            'market_value', 'irr', 'reporting_period_date', 'ingestion_date', 'source_file'
        ]]
        
        df[valid_cols].to_sql('holdings', self.conn, if_exists='append', index=False)
        print(f"💾 Saved {len(df)} rows for {ticker}")

    def get_all_holdings(self):
        return pd.read_sql("SELECT * FROM holdings", self.conn)

# import sqlite3
# import pandas as pd
# from datetime import datetime
# from config import DB_PATH

# class DatabaseManager:
#     def __init__(self):
#         self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
#         self.init_db()

#     def init_db(self):
#         """Initialize schema with temporal decoupling"""
#         c = self.conn.cursor()
        
#         # Holdings Table: The core dataset
#         c.execute('''CREATE TABLE IF NOT EXISTS holdings (
#             id INTEGER PRIMARY KEY,
#             fund_ticker TEXT,
#             fund_name TEXT,
#             manager_name TEXT,
#             vintage_year INTEGER,
#             commitment_amt REAL,
#             market_value REAL,
#             irr REAL,
            
#             # Temporal Fields
#             reporting_period_date DATE,  # The "As Of" date (e.g., 2025-06-30)
#             ingestion_date DATE,         # When we scraped it (e.g., 2025-10-01)
#             source_file TEXT
#         )''')
        
#         self.conn.commit()

#     def insert_holdings(self, ticker, df, source_file):
#         """Bulk insert analyzed holdings"""
#         # Add metadata columns
#         df['fund_ticker'] = ticker
#         df['ingestion_date'] = datetime.now().date()
#         df['source_file'] = source_file
        
#         # Default reporting date to 90 days prior if not found (standard lag)
#         if 'reporting_date' not in df.columns:
#             df['reporting_period_date'] = (datetime.now() - pd.Timedelta(days=90)).date()

#         # Clean numeric columns before insert
#         for col in ['irr', 'market_value', 'commitment']:
#             if col in df.columns:
#                 df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

#         # Map to DB schema
#         db_map = {
#             'fund_name': 'manager_name', # Usually the LP name
#             'vintage': 'vintage_year',
#             'commitment': 'commitment_amt',
#             'market_value': 'market_value',
#             'irr': 'irr'
#         }
#         df = df.rename(columns=db_map)
        
#         # Insert only valid schema columns
#         valid_cols = [c for c in df.columns if c in [
#             'fund_ticker', 'manager_name', 'vintage_year', 'commitment_amt', 
#             'market_value', 'irr', 'reporting_period_date', 'ingestion_date', 'source_file'
#         ]]
        
#         df[valid_cols].to_sql('holdings', self.conn, if_exists='append', index=False)
#         print(f"💾 Saved {len(df)} rows for {ticker}")

#     def get_all_holdings(self):
#         return pd.read_sql("SELECT * FROM holdings", self.conn)s