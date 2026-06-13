import streamlit as st
import json
import os
import pandas as pd
from datetime import datetime

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="Bank System", layout="wide", page_icon="🏦")
st.title("🏦 Stack-Based Bank Transaction System")

# -------------------------------
# BANK SYSTEM
# -------------------------------
class BankSystem:
    def __init__(self, filename="transactions.json"):
        self.filename = filename
        self.undo_stack = []
        self.redo_stack = []
        self.balance = 0
        self.load_data()

    # -------------------------------
    # LOAD DATA 
    # -------------------------------
    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    data = json.load(file)
                    self.undo_stack = data.get("transactions", [])
                    self.redo_stack = data.get("redo_stack", [])
            except json.JSONDecodeError:
                self.undo_stack = []
                self.redo_stack = []
        else:
            with open(self.filename, "w") as file:
                json.dump({"transactions": [], "redo_stack": []}, file)

        # rebuild balance
        self.balance = 0
        for action, amount, _ in self.undo_stack:
            if action == "Deposit":
                self.balance += amount
            else:
                self.balance -= amount

    # -------------------------------
    # SAVE DATA
    # -------------------------------
    def save_data(self):
        with open(self.filename, "w") as file:
            json.dump({
                "transactions": self.undo_stack,
                "redo_stack": self.redo_stack
            }, file, indent=4)

    # -------------------------------
    # OPERATIONS
    # -------------------------------
    def deposit(self, amount):
        if amount <= 0:
            return "❌ Invalid amount"

        self.balance += amount
        self.undo_stack.append(("Deposit", amount, str(datetime.now())))
        self.redo_stack.clear()
        self.save_data()
        return f"✅ Deposited {amount}"

    def withdraw(self, amount):
        if amount <= 0:
            return "❌ Invalid amount"

        if amount > self.balance:
            return "❌ Insufficient funds"

        self.balance -= amount
        self.undo_stack.append(("Withdraw", amount, str(datetime.now())))
        self.redo_stack.clear()
        self.save_data()
        return f"✅ Withdrawn {amount}"

    # -------------------------------
    # UNDO
    # -------------------------------
    def undo(self):
        if not self.undo_stack:
            return "❌ Nothing to undo"

        action, amount, time = self.undo_stack.pop()

        if action == "Deposit":
            self.balance -= amount
        else:
            self.balance += amount

        self.redo_stack.append((action, amount, time))
        self.save_data()
        return f"↩️ Undo {action} {amount}"

    # -------------------------------
    # REDO
    # -------------------------------
    def redo(self):
        if not self.redo_stack:
            return "❌ Nothing to redo"

        action, amount, time = self.redo_stack.pop()

        if action == "Deposit":
            self.balance += amount
        else:
            self.balance -= amount

        self.undo_stack.append((action, amount, time))
        self.save_data()
        return f"↪️ Redo {action} {amount}"


# -------------------------------
# INIT
# -------------------------------
bank = BankSystem()

# -------------------------------
# MENU
# -------------------------------
menu = st.sidebar.radio("📌 Menu", ["Dashboard", "Transactions", "Stack View", "CSV Upload"])

# -------------------------------
# DASHBOARD
# -------------------------------
if menu == "Dashboard":

    col1, col2, col3 = st.columns(3)

    col1.metric("💰 Balance", bank.balance)
    col2.metric("📥 Active Stack", len(bank.undo_stack))
    col3.metric("↩️ Undo Stack", len(bank.redo_stack))

    st.success("System running smoothly 🚀")

# -------------------------------
# TRANSACTIONS
# -------------------------------
elif menu == "Transactions":

    st.subheader("💳 Make Transactions")

    amount = st.number_input("Enter Amount", min_value=0.0, step=1.0)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("Deposit"):
            st.success(bank.deposit(amount))

    with col2:
        if st.button("Withdraw"):
            st.warning(bank.withdraw(amount))

    with col3:
        if st.button("Undo"):
            st.info(bank.undo())

    with col4:
        if st.button("Redo"):
            st.info(bank.redo())

    st.markdown("---")
    st.write(f"### 💰 Current Balance: {bank.balance}")

# -------------------------------
# STACK VIEW
# -------------------------------
elif menu == "Stack View":

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📥 Active Stack")

        if not bank.undo_stack:
            st.warning("Empty stack")
        else:
            for i, (action, amount, _) in enumerate(reversed(bank.undo_stack), 1):
                icon = "💰" if action == "Deposit" else "💸"
                st.write(f"{icon} {i}. {action} → {amount}")

    with col2:
        st.markdown("### ↩️ Undo Stack")

        if not bank.redo_stack:
            st.warning("No undone actions")
        else:
            for i, (action, amount, _) in enumerate(reversed(bank.redo_stack), 1):
                st.write(f"↩️ {i}. {action} → {amount}")

# -------------------------------
# CSV UPLOAD
# -------------------------------
elif menu == "CSV Upload":

    st.subheader("📂 Upload Transactions CSV")

    file = st.file_uploader("Upload CSV", type=["csv"])

    if file is not None:

        df = pd.read_csv(file)
        st.dataframe(df)

        if st.button("Load CSV"):

            for _, row in df.iterrows():
                action = row["type"]
                amount = float(row["amount"])
                time_val = str(row.get("time", datetime.now()))

                if action == "Deposit":
                    bank.undo_stack.append(("Deposit", amount, time_val))
                    bank.balance += amount

                elif action == "Withdraw":
                    bank.undo_stack.append(("Withdraw", amount, time_val))
                    bank.balance -= amount

            bank.save_data()
            st.success("CSV loaded successfully 🎉")