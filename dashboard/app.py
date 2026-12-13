
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="RetailPulse | Intelligence Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent.parent

# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: #07111f;
        color: #f1f5f9;
    }

    [data-testid="stHeader"] {
        background: rgba(7, 17, 31, 0.95);
    }

    [data-testid="stSidebar"] {
        background: #0b1629;
        border-right: 1px solid #243653;
    }

    [data-testid="stSidebar"] h1 {
        color: #ffffff;
        font-size: 27px;
        font-weight: 800;
    }

    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p {
        color: #cbd5e1 !important;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1600px;
    }

    h1, h2, h3 {
        color: #f8fafc !important;
        font-weight: 700 !important;
    }

    .brand-title {
        font-size: 42px;
        font-weight: 800;
        color: #ffffff;
        letter-spacing: -1.5px;
    }

    .brand-title span {
        color: #16a8ff;
    }

    .brand-subtitle {
        color: #a8bad2;
        font-size: 15px;
        margin-top: -5px;
    }

    .section-heading {
        font-size: 21px;
        font-weight: 700;
        color: #f8fafc;
        padding: 5px 0 15px 0;
    }

    .kpi-card {
        background: linear-gradient(135deg, #10294b, #101d35);
        border: 1px solid #1c4774;
        border-radius: 15px;
        padding: 20px;
        min-height: 125px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.15);
    }

    .kpi-card.purple {
        background: linear-gradient(135deg, #251747, #15172e);
        border-color: #58359a;
    }

    .kpi-card.teal {
        background: linear-gradient(135deg, #073c40, #10272f);
        border-color: #087c80;
    }

    .kpi-card.red {
        background: linear-gradient(135deg, #431b2b, #201827);
        border-color: #883449;
    }

    .kpi-label {
        font-size: 13px;
        color: #b7c7dd;
        margin-bottom: 9px;
    }

    .kpi-value {
        font-size: 29px;
        font-weight: 800;
        color: #ffffff;
    }

    .kpi-icon {
        font-size: 25px;
        margin-bottom: 8px;
    }

    .panel {
        background: #0c1a30;
        border: 1px solid #203858;
        border-radius: 15px;
        padding: 15px;
        margin-bottom: 15px;
    }

    .panel-title {
        font-size: 17px;
        font-weight: 700;
        color: #f1f5f9;
        margin-bottom: 12px;
    }

    .insight {
        padding: 13px 8px;
        border-bottom: 1px solid #263954;
        color: #dbe6f5;
        font-size: 14px;
    }

    .insight:last-child {
        border-bottom: none;
    }

    .footer {
        text-align: center;
        color: #647b98;
        font-size: 12px;
        padding: 25px;
    }

    div[data-baseweb="select"] > div {
        background-color: #14233a;
        border-color: #294361;
    }

    [data-testid="stMetric"] {
        background: transparent;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid #263954;
        border-radius: 10px;
    }

    hr {
        border-color: #20334e;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================================
# LOAD DATA
# ==========================================================

@st.cache_data
def load_data():

    customers = pd.read_csv(
        BASE_DIR / "data/processed/customer_segments.csv"
    )

    forecast = pd.read_csv(
        BASE_DIR / "data/processed/demand_forecast_january_2026.csv"
    )

    inventory = pd.read_csv(
        BASE_DIR / "data/processed/inventory_risk_analysis.csv"
    )

    forecast["date"] = pd.to_datetime(forecast["date"])

    return customers, forecast, inventory


try:
    customers, forecast, inventory = load_data()

except Exception as error:
    st.error(f"Unable to load dashboard data: {error}")
    st.stop()


# ==========================================================
# PLOTLY THEME
# ==========================================================

def style_chart(fig, height=320):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter",
            color="#dbeafe",
            size=11
        ),
        height=height,
        margin=dict(l=15, r=15, t=50, b=15),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#cbd5e1")
        ),
        title=dict(
            font=dict(size=15, color="#f1f5f9")
        ),
        xaxis=dict(
            gridcolor="#20334e",
            zerolinecolor="#20334e"
        ),
        yaxis=dict(
            gridcolor="#20334e",
            zerolinecolor="#20334e"
        )
    )

    return fig


# ==========================================================
# SIDEBAR
# ==========================================================

st.sidebar.markdown("# 📊 RetailPulse")
st.sidebar.caption("RETAIL INTELLIGENCE PLATFORM")

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Analytics", "Reports", "About"]
)

st.sidebar.divider()

st.sidebar.markdown("### ⚙️ Dashboard Filters")

all_segments = sorted(
    customers["cluster"].dropna().unique().tolist()
)

selected_segments = st.sidebar.multiselect(
    "Customer Segments",
    options=all_segments,
    default=all_segments
)

all_skus = sorted(
    forecast["sku_id"].astype(str).unique().tolist()
)

selected_skus = st.sidebar.multiselect(
    "Forecast Products",
    options=all_skus,
    default=all_skus
)

all_statuses = sorted(
    inventory["inventory_status"].dropna().unique().tolist()
)

selected_statuses = st.sidebar.multiselect(
    "Inventory Status",
    options=all_statuses,
    default=all_statuses
)

st.sidebar.divider()

st.sidebar.markdown(
    """
    <div style="
        background:linear-gradient(135deg,#10294b,#101d35);
        border:1px solid #1c4774;
        padding:18px;
        border-radius:13px;
        text-align:center;">
        <div style="font-size:25px;">⚡</div>
        <b style="color:#38bdf8;">RetailPulse</b>
        <div style="font-size:12px;color:#b7c7dd;">
            Python · Streamlit · Plotly
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================================
# FILTER DATA
# ==========================================================

filtered_customers = customers[
    customers["cluster"].isin(selected_segments)
].copy()

filtered_forecast = forecast[
    forecast["sku_id"].astype(str).isin(selected_skus)
].copy()

filtered_inventory = inventory[
    inventory["inventory_status"].isin(selected_statuses)
].copy()


# ==========================================================
# HEADER
# ==========================================================

st.markdown(
    """
    <div class="brand-title">📊 Retail<span>Pulse</span></div>
    <div class="brand-subtitle">
        AI-Powered Customer Analytics & Demand Forecasting
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")

if page == "Dashboard":

    # ------------------------------------------------------
    # KPI CALCULATIONS
    # ------------------------------------------------------

    total_customers = filtered_customers["customer_id"].nunique()

    total_forecast = filtered_forecast["predicted_demand"].sum()

    total_inventory = len(filtered_inventory)

    at_risk = len(
        filtered_inventory[
            filtered_inventory["inventory_status"] != "Healthy"
        ]
    )

    risk_percentage = (
        at_risk / total_inventory * 100
        if total_inventory else 0
    )

    st.markdown('<div class="section-heading">Business Overview</div>',
                unsafe_allow_html=True)

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-icon">👥</div>
            <div class="kpi-label">Total Customers</div>
            <div class="kpi-value">{total_customers:,}</div>
        </div>
        """, unsafe_allow_html=True)

    with k2:
        st.markdown(f"""
        <div class="kpi-card purple">
            <div class="kpi-icon">🛒</div>
            <div class="kpi-label">Forecast Demand</div>
            <div class="kpi-value">{total_forecast:,.0f}</div>
            <div class="kpi-label">Predicted units</div>
        </div>
        """, unsafe_allow_html=True)

    with k3:
        st.markdown(f"""
        <div class="kpi-card teal">
            <div class="kpi-icon">📦</div>
            <div class="kpi-label">Inventory Records</div>
            <div class="kpi-value">{total_inventory:,}</div>
        </div>
        """, unsafe_allow_html=True)

    with k4:
        st.markdown(f"""
        <div class="kpi-card red">
            <div class="kpi-icon">⚠️</div>
            <div class="kpi-label">Inventory At Risk</div>
            <div class="kpi-value">{at_risk:,}</div>
            <div class="kpi-label">{risk_percentage:.1f}% of selected records</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.divider()

    # ------------------------------------------------------
    # CUSTOMER SEGMENTATION
    # ------------------------------------------------------

    st.markdown(
        '<div class="section-heading">👥 Customer Segmentation</div>',
        unsafe_allow_html=True
    )

    c1, c2 = st.columns(2)

    with c1:

        if not filtered_customers.empty:

            segment_counts = (
                filtered_customers["cluster"]
                .value_counts()
                .sort_index()
                .rename_axis("Segment")
                .reset_index(name="Customers")
            )

            segment_counts["Segment"] = (
                "Segment " + segment_counts["Segment"].astype(str)
            )

            fig = px.pie(
                segment_counts,
                names="Segment",
                values="Customers",
                hole=0.62,
                title="Customer Distribution by Segment",
                color_discrete_sequence=[
                    "#16a8ff",
                    "#f59e0b",
                    "#18c77a",
                    "#9957f5"
                ]
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent"
            )

            style_chart(fig, 340)

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.info("No customer segments selected.")

    with c2:

        if not filtered_customers.empty:

            fig = px.scatter(
                filtered_customers,
                x="frequency",
                y="monetary",
                color="cluster",
                hover_data=["customer_id", "recency"],
                title="Customer Purchase Behaviour",
                color_discrete_sequence=[
                    "#16a8ff",
                    "#f59e0b",
                    "#18c77a",
                    "#9957f5"
                ],
                labels={
                    "frequency": "Purchase Frequency",
                    "monetary": "Total Spending",
                    "cluster": "Segment"
                },
                opacity=0.65
            )

            style_chart(fig, 340)

            st.plotly_chart(fig, use_container_width=True)

        else:
            st.info("No customer segments selected.")

    st.divider()

    # ------------------------------------------------------
    # DEMAND FORECASTING
    # ------------------------------------------------------

    st.markdown(
        '<div class="section-heading">📈 Demand Forecasting</div>',
        unsafe_allow_html=True
    )

    f1, f2 = st.columns(2)

    if not filtered_forecast.empty:

        with f1:

            daily = (
                filtered_forecast.groupby("date")["predicted_demand"]
                .sum()
                .reset_index()
            )

            fig = px.line(
                daily,
                x="date",
                y="predicted_demand",
                markers=True,
                title="Daily Forecasted Demand",
                labels={
                    "date": "Forecast Date",
                    "predicted_demand": "Predicted Demand"
                }
            )

            fig.update_traces(
                line=dict(color="#16a8ff", width=3),
                marker=dict(size=6)
            )

            style_chart(fig, 340)

            st.plotly_chart(fig, use_container_width=True)

        with f2:

            top_products = (
                filtered_forecast.groupby("sku_id")["predicted_demand"]
                .sum()
                .nlargest(10)
                .reset_index()
            )

            top_products["sku_id"] = (
                top_products["sku_id"].astype(str)
            )

            fig = px.bar(
                top_products.sort_values("predicted_demand"),
                x="predicted_demand",
                y="sku_id",
                orientation="h",
                title="Top 10 Products by Forecast Demand",
                labels={
                    "sku_id": "Product",
                    "predicted_demand": "Forecast Demand"
                },
                color="predicted_demand",
                color_continuous_scale=["#123b69", "#16a8ff"]
            )

            style_chart(fig, 340)

            st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("Select forecast products in the sidebar.")

    st.divider()

    # ------------------------------------------------------
    # INVENTORY RISK
    # ------------------------------------------------------

    st.markdown(
        '<div class="section-heading">📦 Inventory Risk Analysis</div>',
        unsafe_allow_html=True
    )

    i1, i2 = st.columns(2)

    if not filtered_inventory.empty:

        with i1:

            risk_counts = (
                filtered_inventory["inventory_status"]
                .value_counts()
                .rename_axis("Status")
                .reset_index(name="Records")
            )

            status_colors = {
                "Healthy": "#18c77a",
                "Below Safety Stock": "#f59e0b",
                "Reorder Required": "#16a8ff",
                "Critical": "#ef4444"
            }

            fig = px.pie(
                risk_counts,
                names="Status",
                values="Records",
                hole=0.62,
                title="Inventory Risk Distribution",
                color="Status",
                color_discrete_map=status_colors
            )

            style_chart(fig, 340)

            st.plotly_chart(fig, use_container_width=True)

        with i2:

            at_risk_inventory = filtered_inventory[
                filtered_inventory["inventory_status"] != "Healthy"
            ]

            store_risk = (
                at_risk_inventory.groupby("store_id")
                .size()
                .reset_index(name="At Risk Records")
                .nlargest(10, "At Risk Records")
            )

            fig = px.bar(
                store_risk.sort_values("At Risk Records"),
                x="At Risk Records",
                y="store_id",
                orientation="h",
                title="Top 10 Stores by At-Risk Records",
                color="At Risk Records",
                color_continuous_scale=["#8b4513", "#ff9638"]
            )

            style_chart(fig, 340)

            st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("Select inventory statuses in the sidebar.")

    st.divider()

    # ------------------------------------------------------
    # KEY INSIGHTS
    # ------------------------------------------------------

    st.markdown(
        '<div class="section-heading">💡 Key Insights</div>',
        unsafe_allow_html=True
    )

    if not filtered_customers.empty:

        segment_summary = (
            filtered_customers["cluster"].value_counts()
        )

        largest_segment = segment_summary.idxmax()

        largest_segment_pct = (
            segment_summary.max() / len(filtered_customers) * 100
        )

        customer_insight = (
            f"Segment {largest_segment} is the largest selected "
            f"customer group ({largest_segment_pct:.1f}%)."
        )

    else:
        customer_insight = "No customer segments are currently selected."

    if not filtered_forecast.empty:

        product_totals = (
            filtered_forecast.groupby("sku_id")["predicted_demand"].sum()
        )

        top_product = product_totals.idxmax()

        top_product_share = (
            product_totals.max() / product_totals.sum() * 100
            if product_totals.sum() else 0
        )

        forecast_insight = (
            f"{top_product} has the highest forecast demand "
            f"({top_product_share:.1f}% of selected forecast demand)."
        )

    else:
        forecast_insight = "No forecast products are currently selected."

    if not filtered_inventory.empty:

        inventory_insight = (
            f"{risk_percentage:.1f}% of selected inventory records "
            f"are classified as at risk."
        )

    else:
        inventory_insight = "No inventory records are currently selected."

    st.markdown(f"""
    <div class="panel">
        <div class="insight">🟢 &nbsp; {customer_insight}</div>
        <div class="insight">📈 &nbsp; {forecast_insight}</div>
        <div class="insight">⚠️ &nbsp; {inventory_insight}</div>
        <div class="insight">📊 &nbsp; Forecast period: January 1–30, 2026.</div>
    </div>
    """, unsafe_allow_html=True)


# ==========================================================
# ANALYTICS PAGE
# ==========================================================

elif page == "Analytics":

    st.header("📊 Detailed Analytics")

    st.subheader("Customer Data")

    st.dataframe(
        filtered_customers,
        width="stretch",
        hide_index=True
    )

    st.subheader("Demand Forecast Data")

    st.dataframe(
        filtered_forecast,
        width="stretch",
        hide_index=True
    )

    st.subheader("Inventory Analysis Data")

    st.dataframe(
        filtered_inventory,
        width="stretch",
        hide_index=True
    )


# ==========================================================
# REPORTS PAGE
# ==========================================================

elif page == "Reports":

    st.header("📄 Project Reports")

    report_files = [
        "customer_segment_summary.csv",
        "inventory_risk_summary.csv",
        "demand_forecasting_metrics.txt",
        "row_counts.txt"
    ]

    for filename in report_files:

        file_path = BASE_DIR / "reports" / filename

        if file_path.exists():

            st.markdown(f"**{filename}**")

            if filename.endswith(".csv"):

                report = pd.read_csv(file_path)

                st.dataframe(
                    report,
                    width="stretch",
                    hide_index=True
                )

            else:

                with open(file_path, "r") as file:
                    st.code(file.read())

            st.divider()


# ==========================================================
# ABOUT PAGE
# ==========================================================

elif page == "About":

    st.header("About RetailPulse")

    st.markdown("""
    RetailPulse is an AI-powered retail analytics project.

    ### Project Modules

    - Customer segmentation using RFM analysis and KMeans.
    - Demand forecasting using Random Forest.
    - Inventory risk classification.
    - Interactive business intelligence dashboard.

    ### Technology Stack

    - Python
    - Pandas
    - DuckDB
    - Scikit-learn
    - Streamlit
    - Plotly

    ### Dataset

    The project uses a synthetic retail dataset containing
    customer, transaction, product, store and inventory data.
    """)


# ==========================================================
# FOOTER
# ==========================================================

st.markdown("""
<div class="footer">
    RETAILPULSE · RETAIL INTELLIGENCE PLATFORM · 2026
</div>
""", unsafe_allow_html=True)
