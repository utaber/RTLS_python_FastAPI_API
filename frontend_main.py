import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"  # adjust if running elsewhere

st.title("💳 Transaction Manager")

# --- Add Transaction Form ---
st.header("➕ Add a Transaction")

with st.form("transaction_form"):
    type_choice = st.selectbox("Type", ["komputer", "hand sanitizer", "one piece"])
    amount = st.number_input("Amount", min_value=1, step=1)
    price = st.number_input("Price", min_value=1, step=1)
    method_choice = st.selectbox("Method", ["tunai", "Transfer", "nyicil"])
    notes = st.text_area("Notes (optional)", "")

    submitted = st.form_submit_button("Add Transaction")

    if submitted:
        payload = {
            "type": type_choice,
            "amount": int(amount),
            "price": int(price),
            "method": method_choice,
            "notes": notes if notes else None
        }
        response = requests.post(f"{API_URL}/transaction/", json=payload)
        if response.status_code == 200:
            st.success("✅ Transaction added!")
        else:
            st.error(f"❌ Error: {response.text}")

# --- View Transactions ---
st.header("📋 Transaction List")

try:
    response = requests.get(f"{API_URL}/transaction")
    if response.status_code == 200:
        transactions = response.json()
        if transactions:
            for t in transactions:
                with st.container():
                    st.write(f"**{t['type']}** | Amount: {t['amount']} | Price: {t['price']} | Method: {t['method']}")
                    if t.get("notes"):
                        st.caption(f"Notes: {t['notes']}")
                    st.markdown("---")
        else:
            st.info("No transactions found.")
    else:
        st.error(f"Error fetching transactions: {response.text}")
except Exception as e:
    st.error(f"Could not connect to API: {e}")