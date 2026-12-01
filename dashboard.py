
import streamlit as st
import pandas as pd

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="Amazon Data Analytics Dashboard",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    data = pd.read_csv("ecommerce_sample_1000_records.csv")
    data["Order_Date"] = pd.to_datetime(data["Order_Date"])
    return data


try:
    df = load_data()
except FileNotFoundError:
    st.error(
        "CSV not found. CSV and dashboard.py "
        "should be in same folder."
    )
    st.stop()

    # ---------------- AMAZON LOGO & TITLE ----------------

col_logo, col_title = st.columns([1, 4])

with col_logo:
    st.markdown(
        """
        <img src="https://upload.wikimedia.org/wikipedia/commons/0/06/Amazon_2024.svg"
        width="200">
        """,
        unsafe_allow_html=True
    )

with col_title:
    st.title("Amazon Data Analytics Dashboard")
    st.caption(
        "Sales Analytics | Profit Analysis | Order Management"
    )

st.divider()



# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.header("Dashboard Filters")

# Category Filter
categories = sorted(df["Category"].dropna().unique())

selected_categories = st.sidebar.multiselect(
    "Select Categories",
    options=categories,
    default=categories
)

# State Filter (NEW)
states = sorted(df["State"].dropna().unique())

selected_states = st.sidebar.multiselect(
    "Select States",
    options=states,
    default=states
)

# Date Filter
min_date = df["Order_Date"].min().date()
max_date = df["Order_Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Order Status Filter
statuses = sorted(df["Order_Status"].dropna().unique())

selected_statuses = st.sidebar.multiselect(
    "Select Order Status",
    options=statuses,
    default=statuses
)

# ---------------- APPLY FILTERS ----------------
filtered_df = df[
    df["Category"].isin(selected_categories)
    & df["State"].isin(selected_states)
    & df["Order_Status"].isin(selected_statuses)
].copy()

if len(date_range) == 2:
    start_date, end_date = date_range

    filtered_df = filtered_df[
        filtered_df["Order_Date"].dt.date.between(
            start_date, end_date
        )
    ]

st.caption(
    f"Showing {len(filtered_df):,} records out of {len(df):,} total records."
)

if filtered_df.empty:
    st.warning("No records match the selected filters.")
    st.stop()

# ---------------- KPI CALCULATIONS ----------------
total_sales = filtered_df["Net_Sales_INR"].sum()
total_profit = filtered_df["Profit_INR"].sum()
total_orders = filtered_df["Order_ID"].nunique()
total_quantity = filtered_df["Quantity"].sum()

profit_margin = (
    (total_profit / total_sales) * 100
    if total_sales != 0 else 0
)

# ---------------- KPI CARDS ----------------
st.subheader("Key Performance Indicators")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Sales", f"₹{total_sales:,.2f}")
col2.metric("Estimated Profit", f"₹{total_profit:,.2f}")
col3.metric("Total Orders", f"{total_orders:,}")
col4.metric("Quantity Sold", f"{total_quantity:,}")
col5.metric("Profit Margin", f"{profit_margin:.2f}%")

st.divider()

# ---------------- STATE-WISE SALES (NEW) ----------------
st.subheader("State-wise Sales Analysis")

state_sales = (
    filtered_df.groupby("State")["Net_Sales_INR"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(state_sales)

with st.expander("View State-wise Sales Details"):
    state_summary = state_sales.reset_index()
    state_summary.columns = ["State", "Total Sales (INR)"]
    st.dataframe(state_summary, width="stretch")

st.divider()

# ---------------- CATEGORY SALES ----------------
st.subheader("Sales by Category")

category_sales = (
    filtered_df.groupby("Category")["Net_Sales_INR"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(category_sales)

# ---------------- MONTHLY SALES AND PROFIT ----------------
st.subheader("Monthly Sales Trend")

monthly_sales = (
    filtered_df.set_index("Order_Date")
    .resample("MS")["Net_Sales_INR"]
    .sum()
)

st.line_chart(monthly_sales)

st.subheader("Monthly Estimated Profit")

monthly_profit = (
    filtered_df.set_index("Order_Date")
    .resample("MS")["Profit_INR"]
    .sum()
)

st.line_chart(monthly_profit)

# ---------------- TOP 5 PRODUCTS ----------------
st.subheader("Top 5 Products by Quantity Sold")

top_products = (
    filtered_df.groupby("Product_Name")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

st.bar_chart(top_products)

# ---------------- ORDER STATUS ----------------
st.subheader("Order Status Summary")

status_counts = filtered_df["Order_Status"].value_counts()

st.bar_chart(status_counts)

# ---------------- PAYMENT METHODS ----------------
st.subheader("Payment Method Analysis")

payment_counts = filtered_df["Payment_Method"].value_counts()

st.bar_chart(payment_counts)

# ---------------- DATA TABLE ----------------
st.subheader("Order Data")

with st.expander("View Filtered Data"):
    st.dataframe(filtered_df, width="stretch")

# ---------------- DOWNLOAD CSV ----------------
st.subheader("Download Data")

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="Download Filtered CSV",
    data=csv_data,
    file_name="filtered_ecommerce_data.csv",
    mime="text/csv"
)

# ---------------- BUSINESS INSIGHTS ----------------
st.subheader("Business Insights")

category_totals = filtered_df.groupby("Category")["Net_Sales_INR"].sum()

if not category_totals.empty:
    best_category = category_totals.idxmax()
    best_category_sales = category_totals.max()

    st.write(
        f"**1. Top Sales Category:** {best_category} "
        f"with sales of ₹{best_category_sales:,.2f}."
    )

product_totals = filtered_df.groupby("Product_Name")["Quantity"].sum()

if not product_totals.empty:
    best_product = product_totals.idxmax()
    best_product_quantity = product_totals.max()

    st.write(
        f"**2. Most Sold Product:** {best_product} "
        f"with {best_product_quantity:,} units sold."
    )

monthly_totals = (
    filtered_df.set_index("Order_Date")
    .resample("MS")["Net_Sales_INR"]
    .sum()
)

if not monthly_totals.empty and monthly_totals.max() > 0:
    best_month = monthly_totals.idxmax().strftime("%B %Y")
    best_month_sales = monthly_totals.max()

    st.write(
        f"**3. Best Sales Month:** {best_month} "
        f"with sales of ₹{best_month_sales:,.2f}."
    )

status_totals = filtered_df["Order_Status"].value_counts()

if not status_totals.empty:
    common_status = status_totals.idxmax()
    common_status_count = status_totals.max()

    st.write(
        f"**4. Most Common Order Status:** {common_status} "
        f"({common_status_count:,} records)."
    )

