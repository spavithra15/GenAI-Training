import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Superstore Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------
# LOAD DATASET
# --------------------------------

@st.cache_data
def load_data():

    df = pd.read_csv(
        r"D:\Downloads-Dpath\superstore.csv",
        encoding="latin1"
    )

    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])

    return df


df = load_data()

# --------------------------------
# DASHBOARD TITLE
# --------------------------------

st.title("📊 SUPERSTORE SALES ANALYTICS")
st.markdown("### Interactive Business Intelligence Dashboard")
st.write("Analyze sales, profit, products and customer performance.")

st.divider()

# --------------------------------
# SIDEBAR FILTERS
# --------------------------------

st.sidebar.title("🔍 Dashboard Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

categories = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df["Category"].dropna().unique()),
    default=sorted(df["Category"].dropna().unique())
)

segments = st.sidebar.multiselect(
    "Select Customer Segment",
    options=sorted(df["Segment"].dropna().unique()),
    default=sorted(df["Segment"].dropna().unique())
)

ship_modes = st.sidebar.multiselect(
    "Select Ship Mode",
    options=sorted(df["Ship Mode"].dropna().unique()),
    default=sorted(df["Ship Mode"].dropna().unique())
)

# --------------------------------
# FILTER DATA
# --------------------------------

filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories)) &
    (df["Segment"].isin(segments)) &
    (df["Ship Mode"].isin(ship_modes))
]

if filtered_df.empty:
    st.warning("No data available. Please change your filters.")
    st.stop()

# --------------------------------
# KPI CARDS
# --------------------------------

st.subheader("📌 Business Overview")

col1, col2, col3, col4 = st.columns(4)

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_quantity = filtered_df["Quantity"].sum()

col1.metric(
    "💰 Total Sales",
    f"${total_sales:,.2f}"
)

col2.metric(
    "📈 Total Profit",
    f"${total_profit:,.2f}"
)

col3.metric(
    "🛒 Total Orders",
    f"{total_orders:,}"
)

col4.metric(
    "📦 Total Quantity",
    f"{total_quantity:,}"
)

st.divider()

# --------------------------------
# CHART 1 - BAR CHART
# --------------------------------

st.subheader("1️⃣ Category-wise Sales - Bar Chart")

category_sales = filtered_df.groupby(
    "Category", as_index=False
)["Sales"].sum()

fig1 = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    color="Category",
    text_auto=".2s",
    title="Sales Comparison by Category"
)

st.plotly_chart(fig1, use_container_width=True)

# --------------------------------
# CHART 2 - LINE CHART
# --------------------------------

st.subheader("2️⃣ Monthly Sales Trend - Line Chart")

monthly_df = filtered_df.copy()

monthly_df["Month"] = (
    monthly_df["Order Date"]
    .dt.to_period("M")
    .astype(str)
)

monthly_sales = monthly_df.groupby(
    "Month", as_index=False
)["Sales"].sum()

fig2 = px.line(
    monthly_sales,
    x="Month",
    y="Sales",
    markers=True,
    title="Monthly Sales Performance"
)

st.plotly_chart(fig2, use_container_width=True)

# --------------------------------
# CHART 3 - DONUT CHART
# --------------------------------

st.subheader("3️⃣ Regional Sales - Donut Chart")

region_sales = filtered_df.groupby(
    "Region", as_index=False
)["Sales"].sum()

fig3 = px.pie(
    region_sales,
    names="Region",
    values="Sales",
    hole=0.55,
    title="Sales Distribution by Region"
)

st.plotly_chart(fig3, use_container_width=True)

# --------------------------------
# CHART 4 - TREEMAP
# --------------------------------

st.subheader("4️⃣ Product Category - Treemap")

fig4 = px.treemap(
    filtered_df,
    path=["Category", "Sub-Category"],
    values="Sales",
    color="Profit",
    color_continuous_scale="RdYlGn",
    title="Category and Sub-Category Performance"
)

st.plotly_chart(fig4, use_container_width=True)

# --------------------------------
# CHART 5 - SCATTER PLOT
# --------------------------------

st.subheader("5️⃣ Sales vs Profit - Scatter Plot")

fig5 = px.scatter(
    filtered_df,
    x="Sales",
    y="Profit",
    color="Category",
    size="Quantity",
    hover_data=["Product Name", "Region"],
    title="Relationship Between Sales and Profit"
)

st.plotly_chart(fig5, use_container_width=True)

# --------------------------------
# CHART 6 - HISTOGRAM
# --------------------------------

st.subheader("6️⃣ Sales Distribution - Histogram")

fig6 = px.histogram(
    filtered_df,
    x="Sales",
    color="Category",
    nbins=40,
    title="Distribution of Product Sales"
)

st.plotly_chart(fig6, use_container_width=True)

# --------------------------------
# CHART 7 - BOX PLOT
# --------------------------------

st.subheader("7️⃣ Profit Distribution - Box Plot")

fig7 = px.box(
    filtered_df,
    x="Category",
    y="Profit",
    color="Category",
    title="Profit Distribution by Category"
)

st.plotly_chart(fig7, use_container_width=True)

# --------------------------------
# CHART 8 - HEATMAP
# --------------------------------

st.subheader("8️⃣ Sales Performance - Heatmap")

heatmap_data = filtered_df.pivot_table(
    index="Region",
    columns="Category",
    values="Sales",
    aggfunc="sum",
    fill_value=0
)

fig8 = px.imshow(
    heatmap_data,
    text_auto=".2s",
    color_continuous_scale="Viridis",
    title="Region vs Category Sales"
)

st.plotly_chart(fig8, use_container_width=True)

# --------------------------------
# CHART 9 - TOP 10 PRODUCTS
# --------------------------------

st.subheader("9️⃣ Top 10 Products - Horizontal Bar Chart")

top_products = (
    filtered_df.groupby("Product Name", as_index=False)["Sales"]
    .sum()
    .nlargest(10, "Sales")
)

fig9 = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    color="Sales",
    title="Top 10 Best-Selling Products"
)

fig9.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig9, use_container_width=True)

# --------------------------------
# CHART 10 - DISCOUNT VS PROFIT
# --------------------------------

st.subheader("🔟 Discount vs Profit - Scatter Plot")

fig10 = px.scatter(
    filtered_df,
    x="Discount",
    y="Profit",
    color="Category",
    hover_data=["Product Name"],
    title="Impact of Discount on Profit"
)

st.plotly_chart(fig10, use_container_width=True)

# --------------------------------
# CHART 11 - STATE-WISE SALES
# --------------------------------

st.subheader("1️⃣1️⃣ State-wise Sales - Bar Chart")

state_sales = filtered_df.groupby(
    "State", as_index=False
)["Sales"].sum()

state_sales = state_sales.nlargest(15, "Sales")

fig11 = px.bar(
    state_sales,
    x="State",
    y="Sales",
    color="Sales",
    title="Top 15 States by Sales"
)

st.plotly_chart(fig11, use_container_width=True)

# --------------------------------
# DATA TABLE
# --------------------------------

st.divider()

st.subheader("📋 Dataset Preview")

st.dataframe(
    filtered_df.head(100),
    use_container_width=True
)

# --------------------------------
# DOWNLOAD DATASET
# --------------------------------

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Dataset",
    data=csv,
    file_name="filtered_superstore.csv",
    mime="text/csv"
)

# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.success("Superstore Analytics Dashboard Loaded Successfully!")

st.caption("Created using Python, Pandas, Streamlit and Plotly")
