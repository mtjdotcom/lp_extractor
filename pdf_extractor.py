# from docling.document_converter import DocumentConverter, PdfFormatOption
# from docling.datamodel.pipeline_options import PdfPipelineOptions, TableFormerMode
# from docling.datamodel.base_models import InputFormat
# import pandas as pd

# class UniversalParser:
#     def __init__(self):
#         # Configure AI Pipeline: OCR + Table Structure Recognition
#         pipeline_options = PdfPipelineOptions()
#         pipeline_options.do_ocr = True
#         pipeline_options.do_table_structure = True
#         pipeline_options.table_structure_options.mode = TableFormerMode.ACCURATE

#         self.converter = DocumentConverter(
#             format_options={
#                 InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
#             }
#         )

#     def extract_pe_data(self, file_path):
#         """Returns a single cleaned DataFrame of all PE holdings found"""
#         print(f"🤖 AI-Parsing {file_path} (This may take 30s+)...")
        
#         try:
#             result = self.converter.convert(file_path)
#             all_holdings = []

#             for table in result.document.tables:
#                 df = table.export_to_dataframe()
                
#                 # Standardize headers to snake_case
#                 df.columns = [str(c).lower().strip().replace('\n', ' ') for c in df.columns]
                
#                 # Heuristic: Is this a PE Holdings table?
#                 # Must contain 'fund' OR 'partnership' AND 'committed' OR 'market value'
#                 markers = ['fund', 'partnership', 'investment', 'vintage']
#                 metrics = ['committed', 'commitment', 'market value', 'fair value', 'irr']
                
#                 has_marker = any(m in str(df.columns) for m in markers)
#                 has_metric = any(m in str(df.columns) for m in metrics)

#                 if has_marker and has_metric:
#                     df = self._normalize_columns(df)
#                     all_holdings.append(df)

#             if all_holdings:
#                 return pd.concat(all_holdings, ignore_index=True)
#             return pd.DataFrame()

#         except Exception as e:
#             print(f"❌ Parser failed: {e}")
#             return pd.DataFrame()

#     def _normalize_columns(self, df):
#         """Map diverse column names to master schema"""
#         col_map = {
#             'investment name': 'fund_name',
#             'fund': 'fund_name',
#             'partnership': 'fund_name',
#             'vintage year': 'vintage',
#             'committed capital': 'commitment',
#             'market value': 'market_value',
#             'fair value': 'market_value',
#             'net irr': 'irr'
#         }
#         return df.rename(columns=col_map)

from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.pipeline_options import PdfPipelineOptions, TableFormerMode
from docling.datamodel.base_models import InputFormat
import pandas as pd

class UniversalParser:
    def __init__(self):
        # Configure AI Pipeline
        pipeline_options = PdfPipelineOptions()
        pipeline_options.do_ocr = True
        pipeline_options.do_table_structure = True
        
        # Set TableFormer to ACCURATE mode
        # Note: This requires the docling-ibm-models package (auto-installed with docling)
        pipeline_options.table_structure_options.mode = TableFormerMode.ACCURATE

        self.converter = DocumentConverter(
            format_options={
                InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
            }
        )

    def extract_pe_data(self, file_path):
        """Returns a single cleaned DataFrame of all PE holdings found"""
        print(f"🤖 AI-Parsing {file_path} (This may take 30s+)...")
        
        try:
            result = self.converter.convert(file_path)
            all_holdings = []

            for table in result.document.tables:
                df = table.export_to_dataframe()
                
                # Standardize headers to snake_case
                df.columns = [str(c).lower().strip().replace('\n', ' ') for c in df.columns]
                
                # Heuristic: Is this a PE Holdings table?
                markers = ['fund', 'partnership', 'investment', 'vintage']
                metrics = ['committed', 'commitment', 'market value', 'fair value', 'irr']
                
                has_marker = any(m in str(df.columns) for m in markers)
                has_metric = any(m in str(df.columns) for m in metrics)

                if has_marker and has_metric:
                    df = self._normalize_columns(df)
                    all_holdings.append(df)

            if all_holdings:
                return pd.concat(all_holdings, ignore_index=True)
            return pd.DataFrame()

        except Exception as e:
            print(f"❌ Parser failed: {e}")
            return pd.DataFrame()

    def _normalize_columns(self, df):
        """Map diverse column names to master schema"""
        col_map = {
            'investment name': 'fund_name',
            'fund': 'fund_name',
            'partnership': 'fund_name',
            'vintage year': 'vintage',
            'committed capital': 'commitment',
            'market value': 'market_value',
            'fair value': 'market_value',
            'net irr': 'irr'
        }
        return df.rename(columns=col_map)        