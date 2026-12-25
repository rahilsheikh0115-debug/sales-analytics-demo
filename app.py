
import streamlit as st
import pandas as pd
import numpy as np

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# --------------------------------
# GENERATE DEMO DATA
# --------------------------------

@st.cache_data
def generate_data():

    np.random.seed(42)

    number_of_orders = 500

    dates = pd.date_range(
        start="2025-01-01",
        end="2025-12-31",
        periods=number_of_orders
    )

    categories = [
        "Electronics",
        "Fashion",
        "Home & Kitchen",
        "Beauty",
        "Sports"
    ]

    products = [
        "Laptop",
        "Smartphone",
        "Headphones",
        "Shoes",
        "Watch",
        "Mixer",
        "Skincare Kit",
        "Fitness Band"
    ]

    payment_methods = [
        "UPI",
        "Credit Card",
        "Debit Card",
        "Cash"
    ]

    states = [
        "Gujarat",
        "Maharashtra",
        "Delhi",
        "Karnataka",
        "Rajasthan"
    ]

    df = pd.DataFrame({
        "Order_ID": [f"ORD-{i:04d}" for i in range(1, number_of_orders + 1)],
        "Order_Date": dates,
        "Category": np.random.choice(categories, number_of_orders),
        "Product": np.random.choice(products, number_of_orders),
        "Quantity": np.random.randint(1, 6, number_of_orders),
        "Unit_Price": np.random.randint(500, 20000, number_of_orders),
        "Payment_Method": np.random.choice(payment_methods, number_of_orders),
        "State": np.random.choice(states, number_of_orders),
        "Order_Status": np.random.choice(
            ["Delivered", "Pending", "Cancelled"],
            number_of_orders,
            p=[0.75, 0.15, 0.10]
        )
    })

    df["Sales"] = df["Quantity"] * df["Unit_Price"]

    df["Profit"] = (
        df["Sales"] * np.random.uniform(0.08, 0.30, number_of_orders)
    ).round(2)

    return df


df = generate_data()

# --------------------------------
# DASHBOARD HEADER
# --------------------------------

st.title("📊 Sales Analytics Dashboard")

st.subheader("Portfolio Demo Project")

st.markdown(
    "### Explore Sales Performance Through Data"
)

st.write(
    "An interactive dashboard built with Python, Pandas, NumPy and Streamlit."
)

st.info(
    "This dashboard uses randomly generated sample data for demonstration. "
    "It does not contain company sales records."
)

st.divider()

# --------------------------------
# SIDEBAR FILTERS
# --------------------------------

st.sidebar.title("🔎 Dashboard Filters")

st.sidebar.subheader("Select Product Category")

selected_categories = st.sidebar.multiselect(
    "Choose categories",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

st.sidebar.subheader("Select Date Range")

start_date = st.sidebar.date_input(
    "Start Date",
    value=df["Order_Date"].min().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    value=df["Order_Date"].max().date()
)

# --------------------------------
# FILTER DATA
# --------------------------------

filtered_df = df[
    (df["Category"].isin(selected_categories)) &
    (df["Order_Date"].dt.date >= start_date) &
    (df["Order_Date"].dt.date <= end_date)
].copy()

if start_date > end_date:
    st.error("Start date cannot be after end date.")
    st.stop()

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

# --------------------------------
# KEY PERFORMANCE INDICATORS
# --------------------------------

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()
total_units = filtered_df["Quantity"].sum()

st.subheader("📈 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Sales",
    f"₹{total_sales:,.0f}"
)

col2.metric(
    "Total Profit",
    f"₹{total_profit:,.0f}"
)

col3.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col4.metric(
    "Units Sold",
    f"{total_units:,}"
)

st.divider()

# --------------------------------
# MONTHLY SALES ANALYSIS
# --------------------------------

st.subheader("📅 Monthly Sales Analysis")

filtered_df["Month"] = (
    filtered_df["Order_Date"].dt.to_period("M").astype(str)
)

monthly_sales = (
    filtered_df.groupby("Month")["Sales"]
    .sum()
    .reset_index()
)

st.line_chart(
    monthly_sales.set_index("Month")["Sales"],
    x_label="Month",
    y_label="Sales (₹)"
)

# --------------------------------
# MONTHLY PROFIT ANALYSIS
# --------------------------------

st.subheader("💰 Monthly Profit Analysis")

monthly_profit = (
    filtered_df.groupby("Month")["Profit"]
    .sum()
    .reset_index()
)

st.bar_chart(
    monthly_profit.set_index("Month")["Profit"],
    x_label="Month",
    y_label="Profit (₹)"
)

st.divider()

# --------------------------------
# CATEGORY ANALYSIS
# --------------------------------

col1, col2 = st.columns(2)

with col1:

    st.subheader("🛍️ Sales by Category")

    category_sales = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    st.bar_chart(category_sales)

with col2:

    st.subheader("💳 Payment Method Analysis")

    payment_sales = (
        filtered_df.groupby("Payment_Method")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    st.bar_chart(payment_sales)

# --------------------------------
# TOP PRODUCTS
# --------------------------------

st.divider()

st.subheader("🏆 Top 10 Products")

top_products = (
    filtered_df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_products)

# --------------------------------
# STATE-WISE SALES
# --------------------------------

st.subheader("📍 State-wise Sales")

state_sales = (
    filtered_df.groupby("State")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(state_sales)

# --------------------------------
# ORDER STATUS
# --------------------------------

st.subheader("📦 Order Status Analysis")

status_counts = (
    filtered_df["Order_Status"]
    .value_counts()
)

st.bar_chart(status_counts)

# --------------------------------
# SALES DATA TABLE
# --------------------------------

st.divider()

st.subheader("📋 Sales Data")

st.dataframe(
    filtered_df,
    width="stretch",
    hide_index=True
)

# --------------------------------
# DOWNLOAD DATA
# --------------------------------

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Sales Data",
    data=csv_data,
    file_name="portfolio_demo_sales_data.csv",
    mime="text/csv"
)

# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Sales Analytics Portfolio Project | "
    "Built with Python, Pandas, NumPy and Streamlit"
)

st.success("Dashboard loaded successfully! 🎉")
