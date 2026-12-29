import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Smart Expense Tracker", page_icon="💰", layout="wide")

# Dashboard design
st.markdown("""
<style>
.stApp {background-color: #F3F5FC;}
[data-testid="stSidebar"] {background-color: #172554;}
[data-testid="stSidebar"] * {color: white !important;}
h1 {color: #172554;}
</style>
""", unsafe_allow_html=True)

# Expense storage
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# Sidebar navigation
st.sidebar.title("💰 Expense Tracker")
page = st.sidebar.radio("Menu", ["Dashboard", "Add Expense", "History", "Reports"])

df = pd.DataFrame(st.session_state.expenses)

# Dashboard
if page == "Dashboard":
    st.title("Welcome to Your Dashboard 👋")
    st.write("Manage your daily expenses easily.")

    total = df["Amount"].sum() if not df.empty else 0
    count = len(df)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Expenses", f"Rs. {total:,.0f}")
    col2.metric("Transactions", count)
    col3.metric("Average Expense", f"Rs. {total/count:,.0f}" if count else "Rs. 0")

    if not df.empty:
        st.subheader("Expense Chart")
        chart = df.groupby("Category")["Amount"].sum()
        left, right = st.columns(2)

        with left:
            st.bar_chart(chart, color="#6366F1")

        with right:
            fig, ax = plt.subplots()
            ax.pie(chart, labels=chart.index, autopct="%1.1f%%")
            st.pyplot(fig)
            plt.close(fig)

        st.subheader("Smart Spending Suggestion")
        st.info(f"Your highest spending category is {chart.idxmax()}.")

    else:
        st.info("Add your first expense to see your dashboard.")

# Add Expense
elif page == "Add Expense":
    st.title("➕ Add New Expense")

    with st.form("expense_form"):
        amount = st.number_input("Amount (Rs.)", min_value=0, step=100)
        category = st.selectbox("Category", ["Food", "Shopping", "Transport", "Education", "Bills", "Other"])
        description = st.text_input("Description")
        submitted = st.form_submit_button("Save Expense")

        if submitted:
            if amount > 0:
                st.session_state.expenses.append({
                    "Amount": amount,
                    "Category": category,
                    "Description": description
                })
                st.success("Expense added successfully!")
            else:
                st.warning("Enter an amount greater than zero.")

# Expense History
elif page == "History":
    st.title("📋 Expense History")

    if not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)
        if st.button("Clear All Expenses"):
            st.session_state.expenses = []
            st.rerun()
    else:
        st.info("No expenses available.")

# Reports
elif page == "Reports":
    st.title("📊 Expense Reports")

    if not df.empty:
        st.dataframe(df.groupby("Category")["Amount"].sum().reset_index(), use_container_width=True)
        st.download_button(
            "Download CSV Report",
            df.to_csv(index=False),
            "expense_report.csv",
            "text/csv"
        )
    else:
        st.info("No reports available yet.")

st.markdown("---")
st.caption("Smart Expense Tracker | Python + Streamlit")