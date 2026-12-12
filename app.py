import streamlit as st
import pandas as pd
from datetime import date, timedelta
from database import (
    create_table,
    add_medicine,
    get_medicines,
    delete_medicine
)

st.set_page_config(
    page_title="Medicine Inventory System",
    page_icon="💊",
    layout="wide"
)

create_table()

# Login system
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("💊 Medicine Inventory System")
    st.subheader("Admin Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "admin123":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid username or password")

else:
    st.title("💊 Medicine Expiry & Inventory Alert System")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    menu = st.sidebar.selectbox(
        "Menu",
        ["Dashboard", "Add Medicine", "View Medicines", "Reports"]
    )

    medicines = get_medicines()

    if menu == "Dashboard":
        st.header("Dashboard")

        expired = []
        near_expiry = []
        low_stock = []

        for m in medicines:
            expiry = date.fromisoformat(m[4])

            if expiry < date.today():
                expired.append(m)
            elif expiry <= date.today() + timedelta(days=30):
                near_expiry.append(m)

            if m[3] <= 10:
                low_stock.append(m)

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Medicines", len(medicines))
        c2.metric("Expired", len(expired))
        c3.metric("Near Expiry", len(near_expiry))
        c4.metric("Low Stock", len(low_stock))

        st.subheader("Expiry Alerts")
        for m in expired:
            st.error(f"{m[1]} - EXPIRED")

        for m in near_expiry:
            st.warning(f"{m[1]} - Expiring soon")

        st.subheader("Low Stock Alerts")
        for m in low_stock:
            st.warning(f"{m[1]} - Only {m[3]} units left")

    elif menu == "Add Medicine":
        st.header("Add New Medicine")

        with st.form("medicine_form"):
            name = st.text_input("Medicine Name")
            batch = st.text_input("Batch Number")
            quantity = st.number_input(
                "Quantity", min_value=0, step=1
            )
            expiry = st.date_input(
                "Expiry Date",
                min_value=date.today()
            )
            price = st.number_input(
                "Price", min_value=0.0
            )

            submit = st.form_submit_button("Add Medicine")

            if submit:
                if name.strip() and batch.strip():
                    add_medicine(
                        name.strip(),
                        batch.strip(),
                        int(quantity),
                        expiry.isoformat(),
                        float(price)
                    )
                    st.success("Medicine added successfully!")
                else:
                    st.error("Enter medicine name and batch number")

    elif menu == "View Medicines":
        st.header("Medicine Stock")

        if medicines:
            df = pd.DataFrame(
                medicines,
                columns=[
                    "ID", "Name", "Batch",
                    "Quantity", "Expiry Date", "Price"
                ]
            )

            st.dataframe(df, use_container_width=True)

            medicine_id = st.number_input(
                "Enter Medicine ID to delete",
                min_value=1,
                step=1
            )

            if st.button("Delete Medicine"):
                delete_medicine(int(medicine_id))
                st.success("Medicine deleted!")
                st.rerun()
        else:
            st.info("No medicines available.")

    elif menu == "Reports":
        st.header("Medicine Stock Reports")

        if medicines:
            df = pd.DataFrame(
                medicines,
                columns=[
                    "ID", "Name", "Batch",
                    "Quantity", "Expiry Date", "Price"
                ]
            )

            st.dataframe(df, use_container_width=True)

            csv = df.to_csv(index=False).encode("utf-8")

            st.download_button(
                "Download Stock Report",
                data=csv,
                file_name="medicine_report.csv",
                mime="text/csv"
            )
        else:
            st.info("No data available for reports.")