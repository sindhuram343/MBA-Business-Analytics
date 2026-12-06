import streamlit as st

st.set_page_config(
    page_title="Marketing Dashboard",
    layout="wide"
)

st.title("MBA Business Analytics")
st.header("Marketing Performance Dashboard")

st.write("Analyze your marketing campaign performance.")

budget = st.number_input(
    "Enter Marketing Budget (₹)",
    min_value=0.0
)

revenue = st.number_input(
    "Enter Revenue Generated (₹)",
    min_value=0.0
)

clicks = st.number_input(
    "Enter Number of Clicks",
    min_value=0
)

leads = st.number_input(
    "Enter Number of Leads",
    min_value=0
)

conversions = st.number_input(
    "Enter Number of Customers Converted",
    min_value=0
)

st.subheader("Campaign Performance")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Marketing Budget", f"₹{budget:,.0f}")

with col2:
    st.metric("Revenue Generated", f"₹{revenue:,.0f}")

with col3:
    st.metric("Total Clicks", clicks)

st.subheader("Marketing Results")

col4, col5, col6 = st.columns(3)

with col4:
    st.metric("Total Leads", leads)

with col5:
    st.metric("Customers Converted", conversions)

with col6:
    conversion_rate = (
        conversions / leads * 100 if leads > 0 else 0
    )
    st.metric("Conversion Rate", f"{conversion_rate:.1f}%")

st.subheader("Marketing ROI")

if budget > 0:
    roi = ((revenue - budget) / budget) * 100
    st.metric("Return on Marketing Investment", f"{roi:.1f}%")

    if roi > 0:
        st.success("Your marketing campaign is profitable!")
    elif roi < 0:
        st.error("Your marketing campaign is operating at a loss.")
    else:
        st.info("Your marketing campaign has broken even.")
else:
    st.info("Enter a marketing budget to calculate ROI.")
