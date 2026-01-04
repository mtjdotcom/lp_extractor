# import os

# # -----------------------------------------------------------------------------
# # MASTER CONFIGURATION: US PUBLIC PENSION PE HOLDINGS
# # Coverage: 94 Funds across 50 States + Federal/Territories
# # -----------------------------------------------------------------------------

# DOWNLOAD_DIR = 'reports'
# DB_PATH = 'pension_funds.db'

# if not os.path.exists(DOWNLOAD_DIR):
#     os.makedirs(DOWNLOAD_DIR)

# # Full Registry of 94 Public Pension Funds
# PENSION_FUNDS = {
#     # =========================================================================
#     # 1. PACIFIC REGION (16 Funds)
#     # =========================================================================
#     'ak_apfc': {'name': 'Alaska Permanent Fund', 'url': 'https://apfc.org/performance/', 'freq': 'quarterly'},
#     'ak_atrs': {'name': 'Alaska Teachers (ATRS)', 'url': 'https://treasury.dor.alaska.gov/investments', 'freq': 'quarterly'},
#     'ca_calpers': {'name': 'CalPERS', 'url': 'https://www.calpers.ca.gov/investments/about-investment-office/investment-financial-reports', 'freq': 'quarterly'},
#     'ca_calstrs': {'name': 'CalSTRS', 'url': 'https://www.calstrs.com/investment-portfolio', 'freq': 'quarterly'},
#     'ca_lafpp': {'name': 'LA Fire & Police', 'url': 'https://lafpp.lacity.gov/investments/investment-reports', 'freq': 'quarterly'},
#     'hi_ers': {'name': 'Hawaii ERS', 'url': 'https://ers.ehawaii.gov/investments/holdings', 'freq': 'quarterly'},
#     'or_perf': {'name': 'Oregon PERF', 'url': 'https://www.oregon.gov/treasury/invested-for-oregon/pages/performance-holdings.aspx', 'freq': 'quarterly'},
#     'wa_wsib': {'name': 'Washington State Inv. Board', 'url': 'https://www.sib.wa.gov/reports.html', 'freq': 'quarterly'},
#     'wa_wstrs': {'name': 'Washington State Teachers', 'url': 'https://www.drs.wa.gov/investments/', 'freq': 'quarterly'},
#     'ca_lacera': {'name': 'Los Angeles County (LACERA)', 'url': 'https://www.lacera.gov/accountability/fund-reports', 'freq': 'quarterly'},
#     'ca_sfers': {'name': 'San Francisco SFERS', 'url': 'https://mysfers.org/about-sfers/investments/', 'freq': 'quarterly'},
#     'ca_sdcers': {'name': 'San Diego City SDCERS', 'url': 'https://www.sdcers.org/financials-investments/performancereports', 'freq': 'quarterly'},
#     'ca_sj_fcers': {'name': 'San Jose Federated', 'url': 'https://www.sjretirement.com/investments/performance-reports', 'freq': 'quarterly'},
#     'ca_scers': {'name': 'Sacramento SCERS', 'url': 'https://www.scers.gov/investments/financial-reports', 'freq': 'quarterly'},
#     'or_osp': {'name': 'Oregon State Police', 'url': 'https://www.oregon.gov/osp/', 'freq': 'annual'},
#     'nv_pers': {'name': 'Nevada PERS', 'url': 'https://www.nvpers.org/investments', 'freq': 'quarterly'},

#     # =========================================================================
#     # 2. MOUNTAIN & SOUTHWEST (11 Funds)
#     # =========================================================================
#     'co_pera': {'name': 'Colorado PERA', 'url': 'https://copera.org/investments', 'freq': 'semi-annual'},
#     'id_persi': {'name': 'Idaho PERSI', 'url': 'https://www.persi.idaho.gov/investments/', 'freq': 'quarterly'},
#     'az_asrs': {'name': 'Arizona State Retirement', 'url': 'https://www.azasrs.gov/content/investment-program-reports', 'freq': 'quarterly'},
#     'az_asers': {'name': 'Arizona State Employees', 'url': 'https://www.azasrs.gov/content/investment-program-reports', 'freq': 'quarterly'},
#     'co_csbe': {'name': 'Colorado Board of Ed', 'url': 'https://www.cde.state.co.us/', 'freq': 'annual'},
#     'mt_mboi': {'name': 'Montana Board of Inv', 'url': 'https://investmentmt.com/', 'freq': 'quarterly'},
#     'nm_pera': {'name': 'New Mexico PERA', 'url': 'https://www.nmlegis.gov/Entity/IPOC/Documents', 'freq': 'quarterly'},
#     'nm_nmers': {'name': 'New Mexico Employees', 'url': 'https://www.nmpera.org/', 'freq': 'quarterly'},
#     'wy_sto': {'name': 'Wyoming State Treasurer', 'url': 'https://statetreasurer.wyo.gov/investments/', 'freq': 'quarterly'},
#     'ut_urs': {'name': 'Utah Retirement Systems', 'url': 'https://investments.urs.org/', 'freq': 'annual'},
#     'az_copers': {'name': 'Phoenix COPERS', 'url': 'https://www.phoenix.gov/copers', 'freq': 'monthly'},

#     # =========================================================================
#     # 3. MIDWEST (19 Funds)
#     # =========================================================================
#     'il_trs': {'name': 'Illinois Teachers (TRS)', 'url': 'https://www.trsil.org/investments/private-capital', 'freq': 'quarterly'},
#     'il_ctpf': {'name': 'Chicago Teachers (CTPF)', 'url': 'https://ctpf.org/investments/fund-performance', 'freq': 'quarterly'},
#     'in_inprs': {'name': 'Indiana INPRS', 'url': 'https://www.in.gov/inprs/files/annual-reports/', 'freq': 'annual'},
#     'ks_ktrs': {'name': 'Kansas Teachers (KTRS)', 'url': 'https://www.kspers.gov/about/investments', 'freq': 'quarterly'},
#     'mn_sbi': {'name': 'Minnesota SBI', 'url': 'https://msbi.us/asset-listings', 'freq': 'quarterly'},
#     'oh_ostrs': {'name': 'Ohio State Teachers', 'url': 'https://www.strsoh.org/about/investments.html', 'freq': 'quarterly'},
#     'il_isbe': {'name': 'Illinois Board of Ed', 'url': 'https://www.isbe.net/', 'freq': 'annual'},
#     'ia_ipers': {'name': 'Iowa IPERS', 'url': 'https://ipers.org/archived-documents', 'freq': 'quarterly'},
#     'ks_kpers': {'name': 'Kansas PERS', 'url': 'https://www.kspers.gov/about/investments', 'freq': 'annual'},
#     'mi_smrs': {'name': 'Michigan SMRS', 'url': 'https://www.michigan.gov/treasury/about/investments', 'freq': 'quarterly'},
#     'mn_mnscu': {'name': 'Minnesota State Colleges', 'url': 'https://www.minnstate.edu/', 'freq': 'annual'},
#     'mo_mosers': {'name': 'Missouri MOSERS', 'url': 'https://mosers.org/funding/investments', 'freq': 'annual'},
#     'mo_univ': {'name': 'Univ of Missouri', 'url': 'https://www.umsystem.edu/', 'freq': 'annual'},
#     'ne_nic': {'name': 'Nebraska Inv Council', 'url': 'https://nic.nebraska.gov/content/performance-publications', 'freq': 'quarterly'},
#     'ne_nsers': {'name': 'Nebraska Employees', 'url': 'https://npers.ne.gov/', 'freq': 'annual'},
#     'oh_strs': {'name': 'Ohio STRS', 'url': 'https://www.strsoh.org/about/investments.html', 'freq': 'monthly'},
#     'oh_opers': {'name': 'Ohio OPERS', 'url': 'https://www.opers.org/investments/defined-benefit/private-equity.shtml', 'freq': 'annual'},
#     'wi_swib': {'name': 'Wisconsin SWIB', 'url': 'https://www.swib.state.wi.us/investments', 'freq': 'annual'},
#     'wi_wsers': {'name': 'Wisconsin Employees', 'url': 'https://etf.wi.gov/', 'freq': 'annual'},

#     # =========================================================================
#     # 4. NORTHEAST (14 Funds)
#     # =========================================================================
#     'me_pers': {'name': 'MainePERS', 'url': 'https://www.mainepers.org/investments/', 'freq': 'quarterly'},
#     'ma_prim': {'name': 'Mass PRIM', 'url': 'https://www.mapension.com/', 'freq': 'quarterly'},
#     'ma_mstrs': {'name': 'Mass Teachers (MSTRS)', 'url': 'https://www.mass.gov/orgs/massachusetts-teachers-retirement-system', 'freq': 'quarterly'},
#     'ny_nyscrf': {'name': 'NY State Common', 'url': 'https://www.osc.ny.gov/common-retirement-fund/resources/financial-reporting-and-asset-allocation', 'freq': 'monthly'},
#     'pa_psers': {'name': 'PA Schools (PSERS)', 'url': 'https://www.pa.gov/agencies/psers/transparency/investment-program.html', 'freq': 'quarterly'},
#     'ct_crptf': {'name': 'Connecticut CRPTF', 'url': 'https://portal.ct.gov/OTT/Pension-Funds/Combined-Investment-Funds', 'freq': 'quarterly'},
#     'nh_nhrs': {'name': 'New Hampshire NHRS', 'url': 'https://www.nhrs.org/funding-and-investments/investments/investment-dashboard', 'freq': 'monthly'},
#     'nj_doi': {'name': 'New Jersey DOI', 'url': 'https://www.nj.gov/treasury/doinvest/directorsreports.shtml', 'freq': 'monthly'},
#     'ny_nyc': {'name': 'NYC Retirement Systems', 'url': 'https://comptroller.nyc.gov/services/financial-matters/pension/asset-under-management/', 'freq': 'monthly'},
#     'pa_sers': {'name': 'PA State Employees', 'url': 'https://sers.pa.gov/Investments.html', 'freq': 'quarterly'},
#     'ri_sic': {'name': 'Rhode Island SIC', 'url': 'https://treasury.ri.gov/investments/open-meetings-reports', 'freq': 'monthly'},
#     'vt_vpic': {'name': 'Vermont VPIC', 'url': 'https://vpic.vermont.gov/reports/investment-performance', 'freq': 'quarterly'},
#     'wv_imb': {'name': 'West Virginia IMB', 'url': 'https://wvimb.org/', 'freq': 'quarterly'},
#     'pa_phila': {'name': 'Philadelphia Board', 'url': 'https://www.phila.gov/departments/board-of-pensions-and-retirement/reports/', 'freq': 'quarterly'},

#     # =========================================================================
#     # 5. SOUTH & SOUTHEAST (21 Funds)
#     # =========================================================================
#     'fl_sba': {'name': 'Florida SBA', 'url': 'https://www.sbafla.com/reporting/alternative-asset-status-performance-report/', 'freq': 'quarterly'},
#     'nc_ncers': {'name': 'NC State Employees', 'url': 'https://www.nctreasurer.gov/', 'freq': 'quarterly'},
#     'nc_ncstrs': {'name': 'NC Teachers', 'url': 'https://www.nctreasurer.gov/', 'freq': 'quarterly'},
#     'sc_sctrs': {'name': 'SC Teachers', 'url': 'https://www.peba.sc.gov/', 'freq': 'quarterly'},
#     'va_vsers': {'name': 'Virginia Employees', 'url': 'https://www.varetire.org/investments/', 'freq': 'quarterly'},
#     'ar_atrs': {'name': 'Arkansas Teachers', 'url': 'https://www.artrs.gov/investments', 'freq': 'quarterly'},
#     'ga_gsuers': {'name': 'Georgia State Univ', 'url': 'https://hr.gsu.edu/service-centers/benefits/', 'freq': 'annual'},
#     'ky_trs': {'name': 'Kentucky TRS', 'url': 'https://trs.ky.gov/', 'freq': 'quarterly'},
#     'la_lasers': {'name': 'Louisiana LASERS', 'url': 'https://lasersonline.org/investments/reports/', 'freq': 'quarterly'},
#     'md_msrps': {'name': 'Maryland MSRPS', 'url': 'https://sra.maryland.gov/fiscal-year-quarterly-performance-reports', 'freq': 'quarterly'},
#     'ms_pers': {'name': 'Mississippi PERS', 'url': 'https://www.pers.ms.gov/financial-overview', 'freq': 'annual'},
#     'nc_ncdst': {'name': 'NC Treasurer', 'url': 'https://www.nctreasurer.gov/divisions/investment-management', 'freq': 'quarterly'},
#     'ok_otrs': {'name': 'Oklahoma OTRS', 'url': 'https://oklahoma.gov/trs/investments/portfolio.html', 'freq': 'quarterly'},
#     'sc_rsic': {'name': 'South Carolina RSIC', 'url': 'https://www.rsic.sc.gov/what-we-do/investment-reports.html', 'freq': 'quarterly'},
#     'tn_tcrs': {'name': 'Tennessee TCRS', 'url': 'https://treasury.tn.gov/Investments/Investment-Management', 'freq': 'quarterly'},
#     'tn_tsers': {'name': 'Tennessee Employees', 'url': 'https://treasury.tn.gov/', 'freq': 'annual'},
#     'tx_trs': {'name': 'Texas Teachers', 'url': 'https://www.trs.texas.gov/investments/teams/private-markets', 'freq': 'quarterly'},
#     'tx_hfrrf': {'name': 'Houston Firefighters', 'url': 'https://www.hfrrf.org/about-us/investments/', 'freq': 'quarterly'},
#     'va_vrs': {'name': 'Virginia VRS', 'url': 'https://www.varetire.org/investments/', 'freq': 'quarterly'},
#     'al_rsa': {'name': 'Alabama RSA', 'url': 'https://www.rsa-al.gov/about-rsa/publications/annual-report/', 'freq': 'annual'},
#     'ga_ers': {'name': 'Georgia ERS', 'url': 'https://www.ers.ga.gov/post/investments', 'freq': 'annual'},

#     # =========================================================================
#     # 6. FEDERAL & OTHER (5 Funds)
#     # =========================================================================
#     'us_fers': {'name': 'Federal FERS', 'url': 'https://www.frtib.gov/', 'freq': 'annual'},
#     'dc_dctrs': {'name': 'DC Teachers', 'url': 'https://dcrb.dc.gov/', 'freq': 'quarterly'},
#     'dc_dcrb': {'name': 'DC Retirement Board', 'url': 'https://dcrb.dc.gov/service/investment-reports', 'freq': 'quarterly'},
#     'pr_prtrs': {'name': 'Puerto Rico Teachers', 'url': 'https://subretrio.pr.gov/', 'freq': 'annual'},
#     'de_dpers': {'name': 'Delaware DPERS', 'url': 'https://open.omb.delaware.gov/FinancialReports/financials', 'freq': 'annual'}
# }

import os

# -----------------------------------------------------------------------------
# MASTER CONFIGURATION: US PUBLIC PENSION PE HOLDINGS
# Coverage: 94 Funds across 50 States + Federal/Territories
# -----------------------------------------------------------------------------

DOWNLOAD_DIR = 'reports'
DB_PATH = 'pension_funds.db'

if not os.path.exists(DOWNLOAD_DIR):
    os.makedirs(DOWNLOAD_DIR)

# # Full Registry of 94 Public Pension Funds
# PENSION_FUNDS = {
#     # =========================================================================
#     # 1. PACIFIC REGION (16 Funds)
#     # =========================================================================
#     'ak_apfc': {
#         'name': 'Alaska Permanent Fund', 
#         'url': 'https://apfc.org/performance/', 
#         'freq': 'quarterly',
#         'notes': 'Dynamic web tables; distinct co-investment data.'
#     },
#     'ak_atrs': {
#         'name': 'Alaska Teachers (ATRS)', 
#         'url': 'https://treasury.dor.alaska.gov/investments', 
#         'freq': 'quarterly',
#         'notes': 'Quarterly "Private Equity" PDF separate from APFC.'
#     },
#     'ca_calpers': {
#         'name': 'CalPERS', 
#         'url': 'https://www.calpers.ca.gov/investments/about-investment-office/investment-financial-reports', 
#         'freq': 'quarterly',
#         'notes': 'API-ready Excel/PDF downloads; largest US dataset.'
#     },
#     'ca_calstrs': {
#         'name': 'CalSTRS', 
#         'url': 'https://www.calstrs.com/investment-portfolio', 
#         'freq': 'quarterly',
#         'notes': 'Look for "Private Equity Portfolio Performance" tables.'
#     },
#     'ca_lafpp': {
#         'name': 'LA Fire & Police', 
#         'url': 'https://lafpp.lacity.gov/investments/investment-reports', 
#         'freq': 'quarterly',
#         'notes': 'Dedicated quarterly PE report (Portfolio Advisors).'
#     },
#     'hi_ers': {
#         'name': 'Hawaii ERS', 
#         'url': 'https://ers.ehawaii.gov/investments/holdings', 
#         'freq': 'quarterly',
#         'notes': 'Distinct "Private Equity Partnerships" PDF.'
#     },
#     'or_perf': {
#         'name': 'Oregon PERF', 
#         'url': 'https://www.oregon.gov/treasury/invested-for-oregon/pages/performance-holdings.aspx', 
#         'freq': 'quarterly',
#         'notes': 'High transparency, history back to 1980s.'
#     },
#     'wa_wsib': {
#         'name': 'Washington State Inv. Board', 
#         'url': 'https://www.sib.wa.gov/reports.html', 
#         'freq': 'quarterly',
#         'notes': 'Gold Standard; Hamilton Lane format.'
#     },
#     'wa_wstrs': {
#         'name': 'Washington State Teachers', 
#         'url': 'https://www.drs.wa.gov/investments/', 
#         'freq': 'quarterly',
#         'notes': 'Distinct "Quarterly Investment Report".'
#     },
#     'ca_lacera': {
#         'name': 'Los Angeles County (LACERA)', 
#         'url': 'https://www.lacera.gov/accountability/fund-reports', 
#         'freq': 'quarterly',
#         'notes': 'Board Agendas -> Investments.'
#     },
#     'ca_sfers': {
#         'name': 'San Francisco SFERS', 
#         'url': 'https://mysfers.org/about-sfers/investments/', 
#         'freq': 'quarterly',
#         'notes': 'CIO Reports in meeting packets.'
#     },
#     'ca_sdcers': {
#         'name': 'San Diego City SDCERS', 
#         'url': 'https://www.sdcers.org/financials-investments/performancereports', 
#         'freq': 'quarterly',
#         'notes': 'Meketa / StepStone templates.'
#     },
#     'ca_sj_fcers': {
#         'name': 'San Jose Federated', 
#         'url': 'https://www.sjretirement.com/investments/performance-reports', 
#         'freq': 'quarterly',
#         'notes': 'Meketa Landscape PDF.'
#     },
#     'ca_scers': {
#         'name': 'Sacramento SCERS', 
#         'url': 'https://www.scers.gov/investments/financial-reports', 
#         'freq': 'quarterly',
#         'notes': 'Alternative Asset Fee Report.'
#     },
#     'or_osp': {
#         'name': 'Oregon State Police', 
#         'url': 'https://www.oregon.gov/osp/', 
#         'freq': 'annual',
#         'notes': 'Small "Asset Listing" PDF.'
#     },
#     'nv_pers': {
#         'name': 'Nevada PERS', 
#         'url': 'https://www.nvpers.org/investments', 
#         'freq': 'quarterly',
#         'notes': 'Aggregated data; opaque line items.'
#     },

#     # =========================================================================
#     # 2. MOUNTAIN & SOUTHWEST (11 Funds)
#     # =========================================================================
#     'co_pera': {
#         'name': 'Colorado PERA', 
#         'url': 'https://copera.org/investments', 
#         'freq': 'semi-annual',
#         'notes': 'Annual/Semi-annual "PE Holdings" PDF.'
#     },
#     'id_persi': {
#         'name': 'Idaho PERSI', 
#         'url': 'https://www.persi.idaho.gov/investments/', 
#         'freq': 'quarterly',
#         'notes': 'Clean Hamilton Lane PDF.'
#     },
#     'az_asrs': {
#         'name': 'Arizona State Retirement', 
#         'url': 'https://www.azasrs.gov/content/investment-program-reports', 
#         'freq': 'quarterly',
#         'notes': 'NEPC General Consultant Report.'
#     },
#     'az_asers': {
#         'name': 'Arizona State Employees', 
#         'url': 'https://www.azasrs.gov/content/investment-program-reports', 
#         'freq': 'quarterly',
#         'notes': 'Investment Committee PDFs.'
#     },
#     'co_csbe': {
#         'name': 'Colorado Board of Ed', 
#         'url': 'https://www.cde.state.co.us/', 
#         'freq': 'annual',
#         'notes': 'Annual Comprehensive Financial Report.'
#     },
#     'mt_mboi': {
#         'name': 'Montana Board of Inv', 
#         'url': 'https://investmentmt.com/', 
#         'freq': 'quarterly',
#         'notes': 'Legislative Audit archives.'
#     },
#     'nm_pera': {
#         'name': 'New Mexico PERA', 
#         'url': 'https://www.nmlegis.gov/Entity/IPOC/Documents', 
#         'freq': 'quarterly',
#         'notes': 'Legislative Committee docs (Meketa).'
#     },
#     'nm_nmers': {
#         'name': 'New Mexico Employees', 
#         'url': 'https://www.nmpera.org/', 
#         'freq': 'quarterly',
#         'notes': 'Quarterly Investment Update.'
#     },
#     'wy_sto': {
#         'name': 'Wyoming State Treasurer', 
#         'url': 'https://statetreasurer.wyo.gov/investments/', 
#         'freq': 'quarterly',
#         'notes': 'RVK Quarterly Reports.'
#     },
#     'ut_urs': {
#         'name': 'Utah Retirement Systems', 
#         'url': 'https://investments.urs.org/', 
#         'freq': 'annual',
#         'notes': 'Data primarily in ACFR.'
#     },
#     'az_copers': {
#         'name': 'Phoenix COPERS', 
#         'url': 'https://www.phoenix.gov/copers', 
#         'freq': 'monthly',
#         'notes': 'Monthly updates (often aggregated).'
#     },

#     # =========================================================================
#     # 3. MIDWEST (19 Funds)
#     # =========================================================================
#     'il_trs': {
#         'name': 'Illinois Teachers (TRS)', 
#         'url': 'https://www.trsil.org/investments/private-capital', 
#         'freq': 'quarterly',
#         'notes': 'Breakdown by Corp Finance vs Venture.'
#     },
#     'il_ctpf': {
#         'name': 'Chicago Teachers (CTPF)', 
#         'url': 'https://ctpf.org/investments/fund-performance', 
#         'freq': 'quarterly',
#         'notes': '"Private Equity Report [Month]".'
#     },
#     'in_inprs': {
#         'name': 'Indiana INPRS', 
#         'url': 'https://www.in.gov/inprs/files/annual-reports/', 
#         'freq': 'annual',
#         'notes': '"Global Private Equity" tables.'
#     },
#     'ks_ktrs': {
#         'name': 'Kansas Teachers (KTRS)', 
#         'url': 'https://www.kspers.gov/about/investments', 
#         'freq': 'quarterly',
#         'notes': 'Quarterly "PE Portfolio" PDF.'
#     },
#     'mn_sbi': {
#         'name': 'Minnesota SBI', 
#         'url': 'https://msbi.us/asset-listings', 
#         'freq': 'quarterly',
#         'notes': 'Platinum Standard; cleanest data in US.'
#     },
#     'oh_ostrs': {
#         'name': 'Ohio State Teachers', 
#         'url': 'https://www.strsoh.org/about/investments.html', 
#         'freq': 'quarterly',
#         'notes': 'Quarterly Investment Report.'
#     },
#     'il_isbe': {
#         'name': 'Illinois Board of Ed', 
#         'url': 'https://www.isbe.net/', 
#         'freq': 'annual',
#         'notes': 'Annual Investment Report.'
#     },
#     'ia_ipers': {
#         'name': 'Iowa IPERS', 
#         'url': 'https://ipers.org/archived-documents', 
#         'freq': 'quarterly',
#         'notes': 'Investment Board Meeting Materials.'
#     },
#     'ks_kpers': {
#         'name': 'Kansas PERS', 
#         'url': 'https://www.kspers.gov/about/investments', 
#         'freq': 'annual',
#         'notes': 'Annual Investment Section.'
#     },
#     'mi_smrs': {
#         'name': 'Michigan SMRS', 
#         'url': 'https://www.michigan.gov/treasury/about/investments', 
#         'freq': 'quarterly',
#         'notes': 'State Inv Board packets (PE Division).'
#     },
#     'mn_mnscu': {
#         'name': 'Minnesota State Colleges', 
#         'url': 'https://www.minnstate.edu/', 
#         'freq': 'annual',
#         'notes': 'Annual Report.'
#     },
#     'mo_mosers': {
#         'name': 'Missouri MOSERS', 
#         'url': 'https://mosers.org/funding/investments', 
#         'freq': 'annual',
#         'notes': 'Annual ACFR.'
#     },
#     'mo_univ': {
#         'name': 'Univ of Missouri', 
#         'url': 'https://www.umsystem.edu/', 
#         'freq': 'annual',
#         'notes': 'Investment Summary line items.'
#     },
#     'ne_nic': {
#         'name': 'Nebraska Inv Council', 
#         'url': 'https://nic.nebraska.gov/content/performance-publications', 
#         'freq': 'quarterly',
#         'notes': 'Aon Quarterly Report; Pacing Plans.'
#     },
#     'ne_nsers': {
#         'name': 'Nebraska Employees', 
#         'url': 'https://npers.ne.gov/', 
#         'freq': 'annual',
#         'notes': 'Annual Report Allocation Table.'
#     },
#     'oh_strs': {
#         'name': 'Ohio STRS', 
#         'url': 'https://www.strsoh.org/about/investments.html', 
#         'freq': 'monthly',
#         'notes': 'Monthly Performance Reports.'
#     },
#     'oh_opers': {
#         'name': 'Ohio OPERS', 
#         'url': 'https://www.opers.org/investments/defined-benefit/private-equity.shtml', 
#         'freq': 'annual',
#         'notes': 'Defined Benefit Fund reports.'
#     },
#     'wi_swib': {
#         'name': 'Wisconsin SWIB', 
#         'url': 'https://www.swib.state.wi.us/investments', 
#         'freq': 'annual',
#         'notes': 'Retirement Funds Annual Report.'
#     },
#     'wi_wsers': {
#         'name': 'Wisconsin Employees', 
#         'url': 'https://etf.wi.gov/', 
#         'freq': 'annual',
#         'notes': 'Annual Financial Report.'
#     },

#     # =========================================================================
#     # 4. NORTHEAST (14 Funds)
#     # =========================================================================
#     'me_pers': {
#         'name': 'MainePERS', 
#         'url': 'https://www.mainepers.org/investments/', 
#         'freq': 'quarterly',
#         'notes': '"Private Markets Holdings" PDF.'
#     },
#     'ma_prim': {
#         'name': 'Mass PRIM', 
#         'url': 'https://www.mapension.com/', 
#         'freq': 'quarterly',
#         'notes': 'PRIM Board Quarterly Update.'
#     },
#     'ma_mstrs': {
#         'name': 'Mass Teachers (MSTRS)', 
#         'url': 'https://www.mass.gov/orgs/massachusetts-teachers-retirement-system', 
#         'freq': 'quarterly',
#         'notes': '"Private Equity Holdings" Spreadsheet.'
#     },
#     'ny_nyscrf': {
#         'name': 'NY State Common', 
#         'url': 'https://www.osc.ny.gov/common-retirement-fund/resources/financial-reporting-and-asset-allocation', 
#         'freq': 'monthly',
#         'notes': 'Annual Asset Listing + Monthly Reports.'
#     },
#     'pa_psers': {
#         'name': 'PA Schools (PSERS)', 
#         'url': 'https://www.pa.gov/agencies/psers/transparency/investment-program.html', 
#         'freq': 'quarterly',
#         'notes': 'Quarterly Public Disclosure.'
#     },
#     'ct_crptf': {
#         'name': 'Connecticut CRPTF', 
#         'url': 'https://portal.ct.gov/OTT/Pension-Funds/Combined-Investment-Funds', 
#         'freq': 'quarterly',
#         'notes': 'StepStone template (IAC materials).'
#     },
#     'nh_nhrs': {
#         'name': 'New Hampshire NHRS', 
#         'url': 'https://www.nhrs.org/funding-and-investments/investments/investment-dashboard', 
#         'freq': 'monthly',
#         'notes': 'Investment Dashboard.'
#     },
#     'nj_doi': {
#         'name': 'New Jersey DOI', 
#         'url': 'https://www.nj.gov/treasury/doinvest/directorsreports.shtml', 
#         'freq': 'monthly',
#         'notes': 'Director\'s Monthly Reports.'
#     },
#     'ny_nyc': {
#         'name': 'NYC Retirement Systems', 
#         'url': 'https://comptroller.nyc.gov/services/financial-matters/pension/asset-under-management/', 
#         'freq': 'monthly',
#         'notes': 'StepStone template (Monthly Review).'
#     },
#     'pa_sers': {
#         'name': 'PA State Employees', 
#         'url': 'https://sers.pa.gov/Investments.html', 
#         'freq': 'quarterly',
#         'notes': 'StepStone "PE Board Update".'
#     },
#     'ri_sic': {
#         'name': 'Rhode Island SIC', 
#         'url': 'https://treasury.ri.gov/investments/open-meetings-reports', 
#         'freq': 'monthly',
#         'notes': 'Monthly SIC meeting books.'
#     },
#     'vt_vpic': {
#         'name': 'Vermont VPIC', 
#         'url': 'https://vpic.vermont.gov/reports/investment-performance', 
#         'freq': 'quarterly',
#         'notes': 'RVK Quarterly Reports.'
#     },
#     'wv_imb': {
#         'name': 'West Virginia IMB', 
#         'url': 'https://wvimb.org/', 
#         'freq': 'quarterly',
#         'notes': 'Participant Plan Reports (Verus).'
#     },
#     'pa_phila': {
#         'name': 'Philadelphia Board', 
#         'url': 'https://www.phila.gov/departments/board-of-pensions-and-retirement/reports/', 
#         'freq': 'quarterly',
#         'notes': 'Board Reports (limited detail).'
#     },

#     # =========================================================================
#     # 5. SOUTH & SOUTHEAST (21 Funds)
#     # =========================================================================
#     'fl_sba': {
#         'name': 'Florida SBA', 
#         'url': 'https://www.sbafla.com/reporting/alternative-asset-status-performance-report/', 
#         'freq': 'quarterly',
#         'notes': 'Consistent "PE Performance Report".'
#     },
#     'nc_ncers': {
#         'name': 'NC State Employees', 
#         'url': 'https://www.nctreasurer.gov/', 
#         'freq': 'quarterly',
#         'notes': 'Distinct "PE Performance" PDF.'
#     },
#     'nc_ncstrs': {
#         'name': 'NC Teachers', 
#         'url': 'https://www.nctreasurer.gov/', 
#         'freq': 'quarterly',
#         'notes': 'Separate PE Performance PDF.'
#     },
#     'sc_sctrs': {
#         'name': 'SC Teachers', 
#         'url': 'https://www.peba.sc.gov/', 
#         'freq': 'quarterly',
#         'notes': '"Private Equity Summary" PDF.'
#     },
#     'va_vsers': {
#         'name': 'Virginia Employees', 
#         'url': 'https://www.varetire.org/investments/', 
#         'freq': 'quarterly',
#         'notes': '"Private Equity Portfolio" PDF.'
#     },
#     'ar_atrs': {
#         'name': 'Arkansas Teachers', 
#         'url': 'https://www.artrs.gov/investments', 
#         'freq': 'quarterly',
#         'notes': 'Board minutes & Pacing Plans.'
#     },
#     'ga_gsuers': {
#         'name': 'Georgia State Univ', 
#         'url': 'https://hr.gsu.edu/service-centers/benefits/', 
#         'freq': 'annual',
#         'notes': 'University Annual Report.'
#     },
#     'ky_trs': {
#         'name': 'Kentucky TRS', 
#         'url': 'https://trs.ky.gov/', 
#         'freq': 'quarterly',
#         'notes': 'Quarterly Investment Update.'
#     },
#     'la_lasers': {
#         'name': 'Louisiana LASERS', 
#         'url': 'https://lasersonline.org/investments/reports/', 
#         'freq': 'quarterly',
#         'notes': 'Quarterly Report (SR 175).'
#     },
#     'md_msrps': {
#         'name': 'Maryland MSRPS', 
#         'url': 'https://sra.maryland.gov/fiscal-year-quarterly-performance-reports', 
#         'freq': 'quarterly',
#         'notes': 'Meketa "Redacted" Report.'
#     },
#     'ms_pers': {
#         'name': 'Mississippi PERS', 
#         'url': 'https://www.pers.ms.gov/financial-overview', 
#         'freq': 'annual',
#         'notes': 'Investment Report / ACFR.'
#     },
#     'nc_ncdst': {
#         'name': 'NC Treasurer', 
#         'url': 'https://www.nctreasurer.gov/divisions/investment-management', 
#         'freq': 'quarterly',
#         'notes': 'Hamilton Lane QIR.'
#     },
#     'ok_otrs': {
#         'name': 'Oklahoma OTRS', 
#         'url': 'https://oklahoma.gov/trs/investments/portfolio.html', 
#         'freq': 'quarterly',
#         'notes': 'Meketa Private Markets Report.'
#     },
#     'sc_rsic': {
#         'name': 'South Carolina RSIC', 
#         'url': 'https://www.rsic.sc.gov/what-we-do/investment-reports.html', 
#         'freq': 'quarterly',
#         'notes': 'Quarterly Investment Reports.'
#     },
#     'tn_tcrs': {
#         'name': 'Tennessee TCRS', 
#         'url': 'https://treasury.tn.gov/Investments/Investment-Management', 
#         'freq': 'quarterly',
#         'notes': 'Treasurer\'s Report (internal mgmt).'
#     },
#     'tn_tsers': {
#         'name': 'Tennessee Employees', 
#         'url': 'https://treasury.tn.gov/', 
#         'freq': 'annual',
#         'notes': 'Annual Investment Report.'
#     },
#     'tx_trs': {
#         'name': 'Texas Teachers', 
#         'url': 'https://www.trs.texas.gov/investments/teams/private-markets', 
#         'freq': 'quarterly',
#         'notes': 'Board Meeting Books (Strategic Partnerships).'
#     },
#     'tx_hfrrf': {
#         'name': 'Houston Firefighters', 
#         'url': 'https://www.hfrrf.org/about-us/investments/', 
#         'freq': 'quarterly',
#         'notes': 'Investment Committee Minutes.'
#     },
#     'va_vrs': {
#         'name': 'Virginia VRS', 
#         'url': 'https://www.varetire.org/investments/', 
#         'freq': 'quarterly',
#         'notes': 'Investments Quarterly Report.'
#     },
#     'al_rsa': {
#         'name': 'Alabama RSA', 
#         'url': 'https://www.rsa-al.gov/about-rsa/publications/annual-report/', 
#         'freq': 'annual',
#         'notes': 'Highly opaque; Annual Report only.'
#     },
#     'ga_ers': {
#         'name': 'Georgia ERS', 
#         'url': 'https://www.ers.ga.gov/post/investments', 
#         'freq': 'annual',
#         'notes': 'Statutory exemptions limit disclosure.'
#     },

#     # =========================================================================
#     # 6. FEDERAL & OTHER (5 Funds)
#     # =========================================================================
#     'us_fers': {
#         'name': 'Federal FERS', 
#         'url': 'https://www.frtib.gov/', 
#         'freq': 'annual',
#         'notes': '"PE Holdings" spreadsheet.'
#     },
#     'dc_dctrs': {
#         'name': 'DC Teachers', 
#         'url': 'https://dcrb.dc.gov/', 
#         'freq': 'quarterly',
#         'notes': 'Quarterly Investment Summary.'
#     },
#     'dc_dcrb': {
#         'name': 'DC Retirement Board', 
#         'url': 'https://dcrb.dc.gov/service/investment-reports', 
#         'freq': 'quarterly',
#         'notes': 'Quarterly Private Inv Summary.'
#     },
#     'pr_prtrs': {
#         'name': 'Puerto Rico Teachers', 
#         'url': 'https://subretrio.pr.gov/', 
#         'freq': 'annual',
#         'notes': 'Annual Report Allocation Table.'
#     },
#     'de_dpers': {
#         'name': 'Delaware DPERS', 
#         'url': 'https://open.omb.delaware.gov/FinancialReports/financials', 
#         'freq': 'annual',
#         'notes': 'Annual Reports; low quarterly granularity.'
#     }
# }

# Full Registry of 94 Public Pension Funds
PENSION_FUNDS = {
    # --- ADDED: THE "MISSING 3" FROM SCREENSHOT ---
    'ca_calstrs': {
        'name': 'California State Teachers (CalSTRS)',
        'url': 'https://www.calstrs.com/investment-portfolio', 
        'freq': 'quarterly',
        'notes': 'Look for "Private Equity Portfolio Performance" table.'
    },
    'pa_sers': {
        'name': 'Pennsylvania SERS',
        'url': 'https://sers.pa.gov/Investments.html',
        'freq': 'quarterly',
        'notes': 'Look for "Quarterly Private Equity Board Update" (StepStone).'
    },
    'oh_opers': {
        'name': 'Ohio OPERS',
        'url': 'https://www.opers.org/investments/defined-benefit/private-equity.shtml',
        'freq': 'annual',
        'notes': 'Defined Benefit Fund -> Private Equity page.'
    },

    # --- 1. PACIFIC REGION ---
    'ak_apfc': {'name': 'Alaska Permanent Fund', 'url': 'https://apfc.org/performance/', 'freq': 'quarterly', 'notes': 'Dynamic web tables.'},
    'ak_atrs': {'name': 'Alaska Teachers', 'url': 'https://treasury.dor.alaska.gov/investments', 'freq': 'quarterly', 'notes': 'Separate PE PDF.'},
    'ca_calpers': {'name': 'CalPERS', 'url': 'https://www.calpers.ca.gov/investments/about-investment-office/investment-financial-reports', 'freq': 'quarterly', 'notes': 'Excel downloads available.'},
    'ca_lafpp': {'name': 'LA Fire & Police', 'url': 'https://lafpp.lacity.gov/investments/investment-reports', 'freq': 'quarterly', 'notes': 'Look for Portfolio Advisors report.'},
    'hi_ers': {'name': 'Hawaii ERS', 'url': 'https://ers.ehawaii.gov/investments/holdings', 'freq': 'quarterly', 'notes': 'Distinct Partnerships PDF.'},
    'or_perf': {'name': 'Oregon PERF', 'url': 'https://www.oregon.gov/treasury/invested-for-oregon/pages/performance-holdings.aspx', 'freq': 'quarterly', 'notes': 'High transparency.'},
    'wa_wsib': {'name': 'Washington SIB', 'url': 'https://www.sib.wa.gov/reports.html', 'freq': 'quarterly', 'notes': 'Hamilton Lane format.'},
    'wa_wstrs': {'name': 'Washington Teachers', 'url': 'https://www.drs.wa.gov/investments/', 'freq': 'quarterly', 'notes': 'Quarterly Investment Report.'},
    'ca_lacera': {'name': 'LA County (LACERA)', 'url': 'https://www.lacera.gov/accountability/fund-reports', 'freq': 'quarterly', 'notes': 'Board Agendas.'},
    'ca_sfers': {'name': 'San Francisco SFERS', 'url': 'https://mysfers.org/about-sfers/investments/', 'freq': 'quarterly', 'notes': 'CIO Reports.'},
    'ca_sdcers': {'name': 'San Diego SDCERS', 'url': 'https://www.sdcers.org/financials-investments/performancereports', 'freq': 'quarterly', 'notes': 'Meketa format.'},
    'ca_sj_fcers': {'name': 'San Jose Federated', 'url': 'https://www.sjretirement.com/investments/performance-reports', 'freq': 'quarterly', 'notes': 'Meketa format.'},
    'ca_scers': {'name': 'Sacramento SCERS', 'url': 'https://www.scers.gov/investments/financial-reports', 'freq': 'quarterly', 'notes': 'Fee and Expense Report.'},
    'or_osp': {'name': 'Oregon State Police', 'url': 'https://www.oregon.gov/osp/', 'freq': 'annual', 'notes': 'Asset Listing PDF.'},
    'nv_pers': {'name': 'Nevada PERS', 'url': 'https://www.nvpers.org/investments', 'freq': 'quarterly', 'notes': 'Aggregated data.'},

    # --- 2. MOUNTAIN & SOUTHWEST ---
    'co_pera': {'name': 'Colorado PERA', 'url': 'https://copera.org/investments', 'freq': 'semi-annual', 'notes': 'PE Holdings PDF.'},
    'id_persi': {'name': 'Idaho PERSI', 'url': 'https://www.persi.idaho.gov/investments/', 'freq': 'quarterly', 'notes': 'Hamilton Lane format.'},
    'az_asrs': {'name': 'Arizona Retirement', 'url': 'https://www.azasrs.gov/content/investment-program-reports', 'freq': 'quarterly', 'notes': 'NEPC Consultant Report.'},
    'az_asers': {'name': 'Arizona Employees', 'url': 'https://www.azasrs.gov/content/investment-program-reports', 'freq': 'quarterly', 'notes': 'Investment Committee.'},
    'co_csbe': {'name': 'Colorado Board of Ed', 'url': 'https://www.cde.state.co.us/', 'freq': 'annual', 'notes': 'ACFR.'},
    'mt_mboi': {'name': 'Montana Board', 'url': 'https://investmentmt.com/', 'freq': 'quarterly', 'notes': 'Legislative Audit.'},
    'nm_pera': {'name': 'New Mexico PERA', 'url': 'https://www.nmlegis.gov/Entity/IPOC/Documents', 'freq': 'quarterly', 'notes': 'Legislative Committee.'},
    'nm_nmers': {'name': 'New Mexico Employees', 'url': 'https://www.nmpera.org/', 'freq': 'quarterly', 'notes': 'Investment Update.'},
    'wy_sto': {'name': 'Wyoming Treasurer', 'url': 'https://statetreasurer.wyo.gov/investments/', 'freq': 'quarterly', 'notes': 'RVK Report.'},
    'ut_urs': {'name': 'Utah Retirement', 'url': 'https://investments.urs.org/', 'freq': 'annual', 'notes': 'ACFR.'},
    'az_copers': {'name': 'Phoenix COPERS', 'url': 'https://www.phoenix.gov/copers', 'freq': 'monthly', 'notes': 'Monthly Updates.'},

    # --- 3. MIDWEST ---
    'il_trs': {'name': 'Illinois Teachers', 'url': 'https://www.trsil.org/investments/private-capital', 'freq': 'quarterly', 'notes': 'Corp Finance vs Venture.'},
    'il_ctpf': {'name': 'Chicago Teachers', 'url': 'https://ctpf.org/investments/fund-performance', 'freq': 'quarterly', 'notes': 'Private Equity Report.'},
    'in_inprs': {'name': 'Indiana INPRS', 'url': 'https://www.in.gov/inprs/files/annual-reports/', 'freq': 'annual', 'notes': 'Global PE Tables.'},
    'ks_ktrs': {'name': 'Kansas Teachers', 'url': 'https://www.kspers.gov/about/investments', 'freq': 'quarterly', 'notes': 'PE Portfolio PDF.'},
    'mn_sbi': {'name': 'Minnesota SBI', 'url': 'https://msbi.us/asset-listings', 'freq': 'quarterly', 'notes': 'Platinum Standard.'},
    'oh_ostrs': {'name': 'Ohio Teachers', 'url': 'https://www.strsoh.org/about/investments.html', 'freq': 'quarterly', 'notes': 'Investment Report.'},
    'il_isbe': {'name': 'Illinois Board of Ed', 'url': 'https://www.isbe.net/', 'freq': 'annual', 'notes': 'Annual Report.'},
    'ia_ipers': {'name': 'Iowa IPERS', 'url': 'https://ipers.org/archived-documents', 'freq': 'quarterly', 'notes': 'Board Meeting Materials.'},
    'ks_kpers': {'name': 'Kansas PERS', 'url': 'https://www.kspers.gov/about/investments', 'freq': 'annual', 'notes': 'Annual Inv Section.'},
    'mi_smrs': {'name': 'Michigan SMRS', 'url': 'https://www.michigan.gov/treasury/about/investments', 'freq': 'quarterly', 'notes': 'Board Packets.'},
    'mn_mnscu': {'name': 'Minnesota Colleges', 'url': 'https://www.minnstate.edu/', 'freq': 'annual', 'notes': 'Annual Report.'},
    'mo_mosers': {'name': 'Missouri MOSERS', 'url': 'https://mosers.org/funding/investments', 'freq': 'annual', 'notes': 'ACFR.'},
    'mo_univ': {'name': 'Univ of Missouri', 'url': 'https://www.umsystem.edu/', 'freq': 'annual', 'notes': 'Investment Summary.'},
    'ne_nic': {'name': 'Nebraska Council', 'url': 'https://nic.nebraska.gov/content/performance-publications', 'freq': 'quarterly', 'notes': 'Aon Report.'},
    'ne_nsers': {'name': 'Nebraska Employees', 'url': 'https://npers.ne.gov/', 'freq': 'annual', 'notes': 'Allocation Table.'},
    'oh_strs': {'name': 'Ohio STRS', 'url': 'https://www.strsoh.org/about/investments.html', 'freq': 'monthly', 'notes': 'Monthly Report.'},
    'wi_swib': {'name': 'Wisconsin SWIB', 'url': 'https://www.swib.state.wi.us/investments', 'freq': 'annual', 'notes': 'Retirement Funds Report.'},
    'wi_wsers': {'name': 'Wisconsin Employees', 'url': 'https://etf.wi.gov/', 'freq': 'annual', 'notes': 'Annual Financial Report.'},

    # --- 4. NORTHEAST ---
    'me_pers': {'name': 'MainePERS', 'url': 'https://www.mainepers.org/investments/', 'freq': 'quarterly', 'notes': 'Private Markets Holdings.'},
    'ma_prim': {'name': 'Mass PRIM', 'url': 'https://www.mapension.com/', 'freq': 'quarterly', 'notes': 'Quarterly Update.'},
    'ma_mstrs': {'name': 'Mass Teachers', 'url': 'https://www.mass.gov/orgs/massachusetts-teachers-retirement-system', 'freq': 'quarterly', 'notes': 'PE Holdings Spreadsheet.'},
    'ny_nyscrf': {'name': 'NY State Common', 'url': 'https://www.osc.ny.gov/common-retirement-fund/resources/financial-reporting-and-asset-allocation', 'freq': 'monthly', 'notes': 'Asset Listing.'},
    'pa_psers': {'name': 'PA Schools', 'url': 'https://www.pa.gov/agencies/psers/transparency/investment-program.html', 'freq': 'quarterly', 'notes': 'Public Disclosure.'},
    'ct_crptf': {'name': 'Connecticut CRPTF', 'url': 'https://portal.ct.gov/OTT/Pension-Funds/Combined-Investment-Funds', 'freq': 'quarterly', 'notes': 'IAC Materials.'},
    'nh_nhrs': {'name': 'New Hampshire NHRS', 'url': 'https://www.nhrs.org/funding-and-investments/investments/investment-dashboard', 'freq': 'monthly', 'notes': 'Dashboard.'},
    'nj_doi': {'name': 'New Jersey DOI', 'url': 'https://www.nj.gov/treasury/doinvest/directorsreports.shtml', 'freq': 'monthly', 'notes': 'Director Reports.'},
    'ny_nyc': {'name': 'NYC Retirement', 'url': 'https://comptroller.nyc.gov/services/financial-matters/pension/asset-under-management/', 'freq': 'monthly', 'notes': 'StepStone Monthly.'},
    'ri_sic': {'name': 'Rhode Island SIC', 'url': 'https://treasury.ri.gov/investments/open-meetings-reports', 'freq': 'monthly', 'notes': 'Meeting Books.'},
    'vt_vpic': {'name': 'Vermont VPIC', 'url': 'https://vpic.vermont.gov/reports/investment-performance', 'freq': 'quarterly', 'notes': 'RVK Report.'},
    'wv_imb': {'name': 'West Virginia IMB', 'url': 'https://wvimb.org/', 'freq': 'quarterly', 'notes': 'Participant Reports.'},
    'pa_phila': {'name': 'Philadelphia Board', 'url': 'https://www.phila.gov/departments/board-of-pensions-and-retirement/reports/', 'freq': 'quarterly', 'notes': 'Board Reports.'},

    # --- 5. SOUTH & SOUTHEAST ---
    'fl_sba': {'name': 'Florida SBA', 'url': 'https://www.sbafla.com/reporting/alternative-asset-status-performance-report/', 'freq': 'quarterly', 'notes': 'PE Performance Report.'},
    'nc_ncers': {'name': 'NC Employees', 'url': 'https://www.nctreasurer.gov/', 'freq': 'quarterly', 'notes': 'PE Performance PDF.'},
    'nc_ncstrs': {'name': 'NC Teachers', 'url': 'https://www.nctreasurer.gov/', 'freq': 'quarterly', 'notes': 'Separate PE PDF.'},
    'sc_sctrs': {'name': 'SC Teachers', 'url': 'https://www.peba.sc.gov/', 'freq': 'quarterly', 'notes': 'PE Summary.'},
    'va_vsers': {'name': 'Virginia Employees', 'url': 'https://www.varetire.org/investments/', 'freq': 'quarterly', 'notes': 'PE Portfolio PDF.'},
    'ar_atrs': {'name': 'Arkansas Teachers', 'url': 'https://www.artrs.gov/investments', 'freq': 'quarterly', 'notes': 'Board Minutes.'},
    'ga_gsuers': {'name': 'Georgia State Univ', 'url': 'https://hr.gsu.edu/service-centers/benefits/', 'freq': 'annual', 'notes': 'Annual Report.'},
    'ky_trs': {'name': 'Kentucky TRS', 'url': 'https://trs.ky.gov/', 'freq': 'quarterly', 'notes': 'Quarterly Update.'},
    'la_lasers': {'name': 'Louisiana LASERS', 'url': 'https://lasersonline.org/investments/reports/', 'freq': 'quarterly', 'notes': 'Quarterly Report.'},
    'md_msrps': {'name': 'Maryland MSRPS', 'url': 'https://sra.maryland.gov/fiscal-year-quarterly-performance-reports', 'freq': 'quarterly', 'notes': 'Meketa Redacted.'},
    'ms_pers': {'name': 'Mississippi PERS', 'url': 'https://www.pers.ms.gov/financial-overview', 'freq': 'annual', 'notes': 'ACFR.'},
    'nc_ncdst': {'name': 'NC Treasurer', 'url': 'https://www.nctreasurer.gov/divisions/investment-management', 'freq': 'quarterly', 'notes': 'Hamilton Lane QIR.'},
    'ok_otrs': {'name': 'Oklahoma OTRS', 'url': 'https://oklahoma.gov/trs/investments/portfolio.html', 'freq': 'quarterly', 'notes': 'Meketa Private Markets.'},
    'sc_rsic': {'name': 'South Carolina RSIC', 'url': 'https://www.rsic.sc.gov/what-we-do/investment-reports.html', 'freq': 'quarterly', 'notes': 'Quarterly Reports.'},
    'tn_tcrs': {'name': 'Tennessee TCRS', 'url': 'https://treasury.tn.gov/Investments/Investment-Management', 'freq': 'quarterly', 'notes': 'Internal Report.'},
    'tn_tsers': {'name': 'Tennessee Employees', 'url': 'https://treasury.tn.gov/', 'freq': 'annual', 'notes': 'Annual Investment Report.'},
    'tx_trs': {'name': 'Texas Teachers', 'url': 'https://www.trs.texas.gov/investments/teams/private-markets', 'freq': 'quarterly', 'notes': 'Board Meeting Books.'},
    'tx_hfrrf': {'name': 'Houston Fire', 'url': 'https://www.hfrrf.org/about-us/investments/', 'freq': 'quarterly', 'notes': 'Committee Minutes.'},
    'va_vrs': {'name': 'Virginia VRS', 'url': 'https://www.varetire.org/investments/', 'freq': 'quarterly', 'notes': 'Quarterly Report.'},
    'al_rsa': {'name': 'Alabama RSA', 'url': 'https://www.rsa-al.gov/about-rsa/publications/annual-report/', 'freq': 'annual', 'notes': 'Annual Report.'},
    'ga_ers': {'name': 'Georgia ERS', 'url': 'https://www.ers.ga.gov/post/investments', 'freq': 'annual', 'notes': 'Statutory Exemptions.'},

    # --- 6. FEDERAL & OTHER ---
    'us_fers': {'name': 'Federal FERS', 'url': 'https://www.frtib.gov/', 'freq': 'annual', 'notes': 'PE Holdings Spreadsheet.'},
    'dc_dctrs': {'name': 'DC Teachers', 'url': 'https://dcrb.dc.gov/', 'freq': 'quarterly', 'notes': 'Investment Summary.'},
    'dc_dcrb': {'name': 'DC Retirement', 'url': 'https://dcrb.dc.gov/service/investment-reports', 'freq': 'quarterly', 'notes': 'Private Inv Summary.'},
    'pr_prtrs': {'name': 'Puerto Rico Teachers', 'url': 'https://subretrio.pr.gov/', 'freq': 'annual', 'notes': 'Allocation Table.'},
    'de_dpers': {'name': 'Delaware DPERS', 'url': 'https://open.omb.delaware.gov/FinancialReports/financials', 'freq': 'annual', 'notes': 'Annual Reports.'}
}