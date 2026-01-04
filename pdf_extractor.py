from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.pipeline_options import PdfPipelineOptions, TableFormerMode
from docling.datamodel.base_models import InputFormat
import pandas as pd
import re

class UniversalParser:
    def __init__(self):
        pipeline_options = PdfPipelineOptions()
        pipeline_options.do_ocr = True
        pipeline_options.do_table_structure = True
        pipeline_options.table_structure_options.mode = TableFormerMode.ACCURATE

        self.converter = DocumentConverter(
            format_options={
                InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
            }
        )

    def extract_pe_data(self, file_path):
        print(f"🤖 AI-Parsing {file_path}...")
        try:
            result = self.converter.convert(file_path)
            all_holdings = []

            for table in result.document.tables:
                df = table.export_to_dataframe()
                
                # 1. Normalize Headers
                df = self._normalize_columns(df)
                
                # 2. Strict Validation: Must have Identity + Value
                # (We relaxed the check to just 'fund_name' and 'market_value' OR 'commitment')
                has_id = 'fund_name' in df.columns
                has_val = any(c in df.columns for c in ['market_value', 'commitment_amt', 'contributions'])
                
                if has_id and has_val:
                    # Cleanup: Drop "Total" rows and empty names
                    df = df.dropna(subset=['fund_name'])
                    df = df[~df['fund_name'].astype(str).str.lower().str.contains('total', na=False)]
                    all_holdings.append(df)

            if all_holdings:
                print(f"   ✅ Found {len(all_holdings)} valid tables")
                return pd.concat(all_holdings, ignore_index=True)
            else:
                print(f"   ⚠️ No valid PE data tables found.")
                return pd.DataFrame()

        except Exception as e:
            print(f"   ❌ Parser Error: {e}")
            return pd.DataFrame()

    def _normalize_columns(self, df):
        """Map varied pension headers to schema, handling duplicates."""
        
        def clean_col(col):
            # Remove all non-alphanumeric chars and lowercase
            return re.sub(r'[^a-zA-Z0-9]', '', str(col).lower())

        # Expanded Synonym Dictionary
        header_map = {
            # Identity
            'fund': 'fund_name', 'partnership': 'fund_name', 'investment': 'fund_name',
            'manager': 'fund_name', 'fundname': 'fund_name', 'assetname': 'fund_name',
            
            # Vintage
            'vintage': 'vintage_year', 'year': 'vintage_year', 'inception': 'vintage_year',
            
            # Commitments (Money In)
            'commitment': 'commitment_amt', 'committed': 'commitment_amt', 
            'capitalcommit': 'commitment_amt', 'origcommit': 'commitment_amt',
            'paidin': 'contributions', 'contributed': 'contributions', 
            'contribution': 'contributions', 'cost': 'contributions',
            
            # Distributions (Money Out)
            'distributed': 'distributions', 'distribution': 'distributions',
            
            # Value (NAV)
            'marketvalue': 'market_value', 'fairvalue': 'market_value', 
            'nav': 'market_value', 'netassetvalue': 'market_value', 
            'carryingvalue': 'market_value', 'endingvalue': 'market_value',
            
            # Performance
            'netirr': 'irr', 'siirr': 'irr', 'internalrate': 'irr', # Idaho uses SIIRR
            'tvpi': 'tvpi', 'multiple': 'tvpi', 'moic': 'tvpi'
        }

        new_cols = []
        seen_cols = set()

        for col in df.columns:
            cleaned = clean_col(col)
            mapped_name = col # Default to original
            
            # Check for matches
            for key, target in header_map.items():
                if key in cleaned:
                    # Special Case: Avoid mapping "1-Year IRR" to the main 'irr' column
                    if target == 'irr' and '1yr' in cleaned:
                        continue 
                    mapped_name = target
                    break
            
            # Deduplicate: If we see 'irr' twice, name the second one 'irr_2'
            if mapped_name in seen_cols:
                mapped_name = f"{mapped_name}_{len(seen_cols)}"
            
            seen_cols.add(mapped_name)
            new_cols.append(mapped_name)
        
        df.columns = new_cols
        return df