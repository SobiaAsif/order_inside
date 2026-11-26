import pandas as pd
import streamlit as st

st.set_page_config(page_title="Order Insights", layout="wide")
st.title("Order Insights Dashboard")

df = pd.read_csv("data/orders_clean.csv", parse_dates=["order_date"])

regions = sorted(df["region"].unique())
selected = st.sidebar.multiselect("Region", regions, default=regions)
filtered = df[df["region"].isin(selected)]

col1, col2 = st.columns(2)
col1.metric("Total Orders", len(filtered))
col2.metric("Total Sales", f"{filtered['order_value'].sum():,.0f}")

st.subheader("Sales by Region")
st.bar_chart(filtered.groupby("region")["order_value"].sum())

st.subheader("Filtered Data")
st.dataframe(filtered)
