
import streamlit as st
import pandas as pd
import plotly.express as px

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Retail Sales Intelligence",
    page_icon="📊",
    layout="wide"
)

# ================= CUSTOM DESIGN =================
st.markdown("""
<style>
.stApp {
    background: #0b1020;
    color: #e8edff;
}

[data-testid="stSidebar"] {
    background: #10172a;
    border-right: 1px solid #263454;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

h1 {
    color: #f3f6ff !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #dce5ff !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg, #192644, #292652);
    border: 1px solid #35446b;
    padding: 22px 18px;
    border-radius: 16px;
    box-shadow: 0 6px 24px #00000025;
}

[data-testid="stMetricLabel"] {
    color: #aabbe0 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

div[data-testid="stPlotlyChart"] {
    background: #121a2e;
    padding: 10px;
    border: 1px solid #253452;
    border-radius: 16px;
}

.stButton button {
    border-radius: 10px;
}

hr {
    border-color: #263454;
}
</style>
""", unsafe_allow_html=True)

# ================= LOAD DATA =================
df = pd.read_csv("sales_data.csv")
df["Revenue"] = df["Price"] * df["Quantity"]

# ================= SIDEBAR =================
st.sidebar.markdown("# 📊 R.S.I.")
st.sidebar.caption("RETAIL SALES INTELLIGENCE")
st.sidebar.markdown("---")

city_options = ["All Cities"] + sorted(df["City"].unique().tolist())

city_filter = st.sidebar.selectbox(
    "📍 Select City",
    city_options
)

category_options = ["All Categories"] + sorted(
    df["Category"].unique().tolist()
)

category_filter = st.sidebar.selectbox(
    "🛍️ Select Category",
    category_options
)

filtered = df.copy()

if city_filter != "All Cities":
    filtered = filtered[filtered["City"] == city_filter]

if category_filter != "All Categories":
    filtered = filtered[filtered["Category"] == category_filter]

st.sidebar.markdown("---")
st.sidebar.caption("Built with Python • Pandas • Plotly • Streamlit")

# ================= HEADER =================
st.title("Retail Sales Intelligence")
st.markdown(
    "### Business Performance Dashboard"
)

st.caption(
    "Analyze revenue, product performance, "
    "customer locations and sales categories."
)

st.markdown("---")

# ================= KPI CALCULATIONS =================
total_revenue = filtered["Revenue"].sum()
total_units = filtered["Quantity"].sum()
total_records = len(filtered)

product_revenue = filtered.groupby("Product")["Revenue"].sum()

city_revenue = filtered.groupby("City")["Revenue"].sum()

category_revenue = filtered.groupby("Category")["Revenue"].sum()

best_product = (
    product_revenue.idxmax()
    if not product_revenue.empty else "N/A"
)

best_city = (
    city_revenue.idxmax()
    if not city_revenue.empty else "N/A"
)

best_category = (
    category_revenue.idxmax()
    if not category_revenue.empty else "N/A"
)

# ================= KPI CARDS =================
k1, k2, k3, k4 = st.columns(4)

k1.metric("💰 Total Revenue", f"₹{total_revenue:,.0f}")
k2.metric("📦 Units Sold", f"{total_units:,}")
k3.metric("🏆 Top Product", best_product)
k4.metric("📍 Top City", best_city)

st.markdown(" ")

# ================= CHART DATA =================
product_data = (
    filtered.groupby("Product")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Revenue", ascending=False)
)

city_data = (
    filtered.groupby("City")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Revenue", ascending=False)
)

category_data = (
    filtered.groupby("Category")["Revenue"]
    .sum()
    .reset_index()
)

quantity_data = (
    filtered.groupby("Product")["Quantity"]
    .sum()
    .reset_index()
    .sort_values("Quantity", ascending=False)
)

# ================= CHART THEME =================
chart_theme = {
    "template": "plotly_dark",
    "paper_bgcolor": "#121a2e",
    "plot_bgcolor": "#121a2e",
    "font": {"color": "#e8edff"},
    "margin": dict(l=20, r=20, t=60, b=20)
}

# ================= PRODUCT REVENUE =================
st.subheader("📈 Product Performance")

fig_product = px.bar(
    product_data,
    x="Product",
    y="Revenue",
    color="Product",
    text="Revenue"
)

fig_product.update_layout(
    **chart_theme,
    showlegend=False,
    title="Revenue by Product"
)

fig_product.update_traces(
    texttemplate="₹%{text:,.0f}",
    textposition="outside",
    marker_line_width=0
)

# ================= CATEGORY DONUT =================
fig_category = px.pie(
    category_data,
    names="Category",
    values="Revenue",
    hole=0.65
)

fig_category.update_layout(
    **chart_theme,
    title="Revenue Distribution by Category",
    legend_title="Category"
)

fig_category.update_traces(
    textinfo="label+percent",
    marker_line_width=2,
    marker_line_color="#121a2e"
)

# Display first row
left, right = st.columns([1.5, 1])

with left:
    st.plotly_chart(fig_product, width="stretch")

with right:
    st.plotly_chart(fig_category, width="stretch")

# ================= CITY & QUANTITY =================
st.markdown("---")
st.subheader("🌍 Sales Insights")

fig_city = px.bar(
    city_data,
    x="City",
    y="Revenue",
    color="City",
    text="Revenue"
)

fig_city.update_layout(
    **chart_theme,
    title="City-wise Revenue",
    showlegend=False
)

fig_city.update_traces(
    texttemplate="₹%{text:,.0f}",
    textposition="outside"
)

fig_quantity = px.bar(
    quantity_data,
    x="Product",
    y="Quantity",
    color="Product"
)

fig_quantity.update_layout(
    **chart_theme,
    title="Quantity Sold by Product",
    showlegend=False
)

left, right = st.columns(2)

with left:
    st.plotly_chart(fig_city, width="stretch")

with right:
    st.plotly_chart(fig_quantity, width="stretch")

# ================= BUSINESS INSIGHTS =================
st.markdown("---")
st.subheader("💡 Key Business Insights")

i1, i2, i3 = st.columns(3)

i1.info(f"🏆 Highest Revenue Product\n\n{best_product}")
i2.info(f"📍 Top Performing City\n\n{best_city}")
i3.info(f"🛍️ Best Category\n\n{best_category}")

# ================= RANKING TABLE =================
st.subheader("🥇 Product Revenue Ranking")

ranking = product_data.copy()
ranking["Revenue"] = ranking["Revenue"].map(
    lambda x: f"₹{x:,.0f}"
)

ranking = ranking.rename(
    columns={
        "Product": "Product Name",
        "Revenue": "Total Revenue"
    }
)

st.dataframe(
    ranking,
    width="stretch",
    hide_index=True
)

# ================= DATA TABLE =================
st.markdown("---")
st.subheader("📋 Detailed Sales Data")

st.dataframe(
    filtered,
    width="stretch",
    hide_index=True
)

# ================= FOOTER =================
st.markdown("---")
st.caption(
    "Retail Sales Intelligence Dashboard | "
    "Created using Python, Pandas, Plotly and Streamlit"
)
