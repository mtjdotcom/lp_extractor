import streamlit as st
import pandas as pd
import plotly.express as px
from database import DatabaseManager
import time

# Page Config
st.set_page_config(
    page_title="Pension PE Tracker",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize DB
db = DatabaseManager()

# Sidebar
with st.sidebar:
    st.header("Control Panel")
    st.write("Manage your data pipeline here.")
    
    if st.button("🔄 Refresh Data (Run Pipeline)"):
        with st.status("Running Data Pipeline...", expanded=True) as status:
            st.write("Checking for new reports...")
            # In a real app, you might trigger this asynchronously
            # For this local version, we import the scheduler function
            from scheduler import run_pipeline
            run_pipeline() 
            st.write("Pipeline complete!")
            status.update(label="Data Refresh Complete!", state="complete", expanded=False)
            time.sleep(1)
            st.rerun()

    st.divider()
    st.caption("v1.0.0 | Built with Streamlit & Docling")

# Main Content
st.title("📊 Public Pension Private Equity Tracker")
st.markdown("Track holdings, commitments, and performance across 94 US public pension funds.")

# 1. Load Data
try:
    df = db.get_all_holdings()
except Exception as e:
    st.error(f"Database Error: {e}")
    df = pd.DataFrame()

# 2. Key Metrics Row
col1, col2, col3, col4 = st.columns(4)

if not df.empty:
    total_assets = df['market_value'].sum()
    unique_funds = df['fund_ticker'].nunique()
    unique_managers = df['manager_name'].nunique()
    # Filter out 0s for a more accurate average
    avg_irr = df[df['irr'] != 0]['irr'].mean()

    col1.metric("Total PE Assets", f"${total_assets/1e9:,.1f}B", help="Sum of Market Value across all holdings")
    col2.metric("Pension Funds", unique_funds, help="Number of distinct state/municipal funds tracked")
    col3.metric("GP Managers", unique_managers, help="Number of unique Private Equity firms (e.g. Blackstone)")
    col4.metric("Avg Portfolio IRR", f"{avg_irr:.1f}%", help="Simple average of reported Net IRRs")
else:
    col1.metric("Total PE Assets", "$0.0B")
    col2.metric("Pension Funds", "0")
    col3.metric("GP Managers", "0")
    col4.metric("Avg Portfolio IRR", "0.0%")

st.divider()

# 3. Main Data View
if not df.empty:
    # --- Filters ---
    c1, c2 = st.columns([2, 1])
    with c1:
        search_term = st.text_input("🔍 Search Fund Manager", placeholder="e.g. Thoma Bravo, Sequoia, KKR...")
    with c2:
        fund_filter = st.multiselect("Filter by Pension Fund", df['fund_ticker'].unique())

    # Apply Filters
    filtered_df = df.copy()
    if search_term:
        filtered_df = filtered_df[filtered_df['manager_name'].str.contains(search_term, case=False, na=False)]
    if fund_filter:
        filtered_df = filtered_df[filtered_df['fund_ticker'].isin(fund_filter)]

    # --- Tabs ---
    tab1, tab2, tab3 = st.tabs(["📋 Holdings Table", "📈 Allocation Charts", "💾 Export Data"])

    with tab1:
        st.subheader(f"Holdings ({len(filtered_df):,})")
        
        # Display Table with Formatting
        st.dataframe(
            filtered_df[[
                'fund_ticker', 'manager_name', 'vintage_year', 
                'commitment_amt', 'market_value', 'irr', 'reporting_period_date'
            ]].sort_values(by='market_value', ascending=False),
            column_config={
                "fund_ticker": st.column_config.TextColumn("Pension Fund"),
                "manager_name": "PE Partnership Name",
                "vintage_year": st.column_config.NumberColumn("Vintage", format="%d"),
                "commitment_amt": st.column_config.NumberColumn("Commitment", format="$%.2f"),
                "market_value": st.column_config.NumberColumn("Market Value", format="$%.2f"),
                "irr": st.column_config.NumberColumn("IRR (%)", format="%.2f%%"),
                "reporting_period_date": "As Of Date"
            },
            use_container_width=True,
            height=600
        )

    with tab2:
        st.subheader("Portfolio Analytics")
        
        c_chart1, c_chart2 = st.columns(2)
        
        with c_chart1:
            # Top 10 Pension Funds by PE AUM
            top_funds = df.groupby('fund_ticker')['market_value'].sum().nlargest(10).reset_index()
            fig_bar = px.bar(
                top_funds, 
                x='fund_ticker', 
                y='market_value',
                title="Top 10 Funds by PE Allocation",
                labels={'market_value': 'Total Market Value', 'fund_ticker': 'Pension Fund'},
                color='market_value',
                color_continuous_scale='Viridis'
            )
            st.plotly_chart(fig_bar, use_container_width=True)

        with c_chart2:
            # Vintage Year Exposure
            if 'vintage_year' in df.columns:
                vintage_counts = df['vintage_year'].value_counts().reset_index()
                vintage_counts.columns = ['vintage_year', 'count']
                # Filter noise (e.g. 0 or very old years if data is messy)
                vintage_counts = vintage_counts[(vintage_counts['vintage_year'] > 1990) & (vintage_counts['vintage_year'] < 2030)]
                
                fig_line = px.bar(
                    vintage_counts.sort_values('vintage_year'), 
                    x='vintage_year', 
                    y='count',
                    title="Holdings by Vintage Year",
                    labels={'vintage_year': 'Vintage', 'count': 'Number of Partnerships'}
                )
                st.plotly_chart(fig_line, use_container_width=True)

    with tab3:
        st.subheader("Download Dataset")
        st.write("Download the full currently filtered dataset as a CSV file.")
        
        csv = filtered_df.to_csv(index=False).encode('utf-8')
        
        st.download_button(
            label="📥 Download CSV",
            data=csv,
            file_name=f"pe_holdings_export_{time.strftime('%Y%m%d')}.csv",
            mime='text/csv',
        )

else:
    # Empty State
    st.info("👋 Welcome! The database is currently empty.")
    st.markdown("""
    **To get started:**
    1. Open your terminal.
    2. Run `python scheduler.py` to start the scraper.
    3. Wait for data to populate, then refresh this page.
    """)

# import streamlit as st
# import pandas as pd
# import plotly.express as px
# from database import DatabaseManager

# st.set_page_config(page_title="Pension PE Tracker", layout="wide")
# db = DatabaseManager()

# st.title("📊 Public Pension Private Equity Tracker")

# # Load Data
# df = db.get_all_holdings()

# if df.empty:
#     st.warning("Database is empty. Run `python scheduler.py` to fetch data.")
# else:
#     # KPI Row
#     col1, col2, col3 = st.columns(3)
#     col1.metric("Total PE Assets Tracked", f"${df['market_value'].sum()/1e9:,.1f}B")
#     col2.metric("Funds Tracked", df['fund_ticker'].nunique())
#     col3.metric("Unique PE Managers", df['manager_name'].nunique())

#     # Search
#     search = st.text_input("🔍 Search Fund Manager (e.g. Blackstone, KKR)")
#     if search:
#         df = df[df['manager_name'].str.contains(search, case=False, na=False)]

#     # Main Table
#     st.dataframe(df, use_container_width=True)

#     # Visuals
#     col_chart1, col_chart2 = st.columns(2)
    
#     with col_chart1:
#         st.subheader("Allocation by Pension Fund")
#         alloc = df.groupby('fund_ticker')['market_value'].sum().reset_index()
#         fig1 = px.bar(alloc, x='fund_ticker', y='market_value')
#         st.plotly_chart(fig1)

#     with col_chart2:
#         st.subheader("IRR Distribution")
#         # Filter realistic IRRs (-30% to 100%)
#         irr_clean = df[(df['irr'] > -30) & (df['irr'] < 100)]
#         fig2 = px.histogram(irr_clean, x='irr', nbins=50)
#         st.plotly_chart(fig2)
