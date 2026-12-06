
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("MBA Business Analytics")
st.header("Sales Performance Dashboard")

st.write("Analyze your business sales performance.")

sales = st.number_input("Enter Total Sales (₹)", min_value=0)
orders = st.number_input("Enter Number of Orders", min_value=0)
target = st.number_input("Enter Sales Target (₹)", min_value=0)

st.subheader("Business Performance")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Sales", f"₹{sales:,.0f}")

with col2:
    st.metric("Total Orders", orders)

with col3:
    st.metric("Average Order Value",
              f"₹{sales/orders:,.2f}" if orders > 0 else "₹0")

if target > 0:
    achievement = (sales / target) * 100
    st.metric("Target Achievement", f"{achievement:.1f}%")

    if sales >= target:
        st.success("Sales target achieved!")
    else:
        st.warning("Sales target not achieved yet.")

st.subheader("Sales Summary")

data = pd.DataFrame({
    "Category": ["Total Sales", "Remaining Target"],
    "Amount": [sales, max(target-sales, 0)]
})

st.bar_chart(data.set_index("Category"))
