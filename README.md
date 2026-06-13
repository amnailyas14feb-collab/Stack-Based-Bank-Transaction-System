# 🏦 Bank Transaction System (Stack-Based)

[![Live Demo](https://img.shields.io/badge/Live-Demo-brightgreen?style=for-the-badge&logo=streamlit)](https://stack-based-bank-transaction-system-dsa2026.streamlit.app/)

A modern, Streamlit-powered banking simulation that demonstrates the practical use of **Stack Data Structures** (LIFO) for managing transaction history, undos, and redos.

## 📌 Project Overview
This project simulates real-world banking operations such as deposits and withdrawals. By utilizing two stacks, it provides a robust "Undo" and "Redo" functionality, mimicking features found in professional software.

---

## 🚀 Key Features
- **Real-time Transactions:** Perform deposits and withdrawals with instant balance updates.
- **Undo/Redo System:** Navigate through your transaction history using stack-based logic.
- **Data Persistence:** Transactions are saved to `transactions.json`, ensuring your balance is preserved between sessions.
- **Stack Visualization:** View the internal state of the "Active Stack" and the "Redo Stack" in real-time.
- **Bulk Import:** Upload CSV files to process multiple transactions at once.
- **Dashboard:** At-a-glance metrics for balance and stack sizes.

---

## 🧠 Data Structures & Logic
- **Active Stack (Undo Stack):** Stores all successful transactions. When "Undo" is clicked, the last item is popped and pushed to the Redo Stack.
- **Redo Stack:** Stores undone actions. When "Redo" is clicked, the action is popped from here and pushed back to the Active Stack.
- **LIFO (Last-In, First-Out):** The core principle driving the transaction management.

---

## 📂 Project Structure
```text
C:\Users\dell\Desktop\DSA PROJECT\
├── bank_transactions.csv  # Sample CSV for bulk upload
├── main.py                # Core Streamlit application
├── README.md              # Project documentation
├── requirements.txt       # Python dependencies
└── transactions.json      # Persistent data storage
```

---

## ⚙️ Installation & Setup

1. **Clone or download** the repository.
2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🖥️ How to Run
Launch the application using Streamlit:
```bash
streamlit run main.py
```

---

## 📊 CSV Import Format
When using the "CSV Upload" feature, ensure your file follows this structure:
| type | amount | time |
| :--- | :--- | :--- |
| Deposit | 1000 | 2026-01-01 09:00:00 |
| Withdraw | 500 | 2026-01-01 10:30:00 |

*Note: The `time` column is optional; the system will use the current timestamp if omitted.*

---

## 🛠️ Technologies Used
- **Python 3.x**
- **Streamlit** (Frontend UI)
- **Pandas** (Data Handling)
- **JSON** (Local Persistence)
