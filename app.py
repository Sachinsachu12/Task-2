import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="Sales & Revenue Dashboard",
    layout="wide"
)

st.title("📊 Sales & Revenue Analysis Dashboard")

# File Upload
uploaded_file = st.sidebar.file_uploader(
    "Upload Excel or CSV File",
    type=["csv", "xlsx"]
)

if uploaded_file:

    # Read Data
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    # Convert Date
    df['Date'] = pd.to_datetime(df['Date'])

    st.sidebar.header("Filters")

    # Product Filter
    products = st.sidebar.multiselect(
        "Select Product",
        options=df["Product"].unique(),
        default=df["Product"].unique()
    )

    filtered_df = df[df["Product"].isin(products)]

    # KPIs
    total_sales = filtered_df["Sales"].sum()
    total_quantity = filtered_df["Quantity"].sum()
    avg_sales = filtered_df["Sales"].mean()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", f"₹{total_sales:,.0f}")
    col2.metric("Units Sold", f"{total_quantity:,}")
    col3.metric("Average Sale", f"₹{avg_sales:,.0f}")

    st.divider()

    # Revenue Trend
    revenue_trend = filtered_df.groupby(
        filtered_df['Date'].dt.to_period('M')
    )['Sales'].sum().reset_index()

    revenue_trend['Date'] = revenue_trend['Date'].astype(str)

    fig1 = px.line(
        revenue_trend,
        x='Date',
        y='Sales',
        title='Monthly Revenue Trend',
        markers=True
    )

    st.plotly_chart(fig1, use_container_width=True)

    # Top Products
    product_sales = filtered_df.groupby(
        "Product"
    )["Sales"].sum().reset_index()

    fig2 = px.bar(
        product_sales,
        x="Product",
        y="Sales",
        title="Top Performing Products",
        color="Sales"
    )

    st.plotly_chart(fig2, use_container_width=True)

    # Category Distribution
    category_sales = filtered_df.groupby(
        "Category"
    )["Sales"].sum().reset_index()

    fig3 = px.pie(
        category_sales,
        values="Sales",
        names="Category",
        title="Revenue by Category"
    )

    st.plotly_chart(fig3, use_container_width=True)

    # Data Preview
    st.subheader("Dataset Preview")
    st.dataframe(filtered_df)

else:
    st.info("Upload a CSV or Excel file to begin.")