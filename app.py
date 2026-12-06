import streamlit as st
st.sidebar.title("MBA Business Analytics")

page = st.sidebar.radio(
    "Choose Dashboard",
    ["Financial Performance", "Sales Dashboard"]
)

if page == "Financial Performance":
    st.title('MBA Business Dashboard')
    st.header('Financial Performance')
    
    sales = st.number_input('Enter Total Sales', min_value=0)
    expenses = st.number_input('Enter Total Expenses', min_value=0)
    
    profit = sales - expenses
    
    st.metric('Total Sales', sales)
    st.metric('Total Expenses', expenses)
    st.metric('Net Profit', profit)
    
    if profit > 0:
        st.success('The business is profitable!')
    elif profit < 0:
        st.error('The business is operating at a loss.')
    else:
        st.info('The business has reached break-even.')

st.sidebar.title("MBA Business Analytics")

page = st.sidebar.radio(
    "Choose Dashboard",
    ["Financial Performance", "Sales Dashboard"]
)

elif page == "Sales Dashboard":
    import sales_dashboard
    
