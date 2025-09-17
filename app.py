import streamlit as st
import random
import hashlib
import datetime

# ------------------------
# Mock Databases
# ------------------------
if "transactions" not in st.session_state:
    st.session_state.transactions = []
if "savings" not in st.session_state:
    st.session_state.savings = 0.0
if "goals" not in st.session_state:
    st.session_state.goals = {}
if "streak" not in st.session_state:
    st.session_state.streak = 0
if "ledger" not in st.session_state:
    st.session_state.ledger = []
if "investments" not in st.session_state:
    st.session_state.investments = {"ETF":0.0, "Crypto":0.0}
if "insurance" not in st.session_state:
    st.session_state.insurance = {"coverage":5000, "active":True}

# ------------------------
# Utility Functions
# ------------------------
def add_transaction(amount: float):
    """Simulate a transaction and round-up savings"""
    st.session_state.transactions.append(amount)
    round_up = (100 - (amount % 100)) % 100
    st.session_state.savings += round_up
    st.session_state.ledger.append({
        "id": hashlib.sha256(str(datetime.datetime.now()).encode()).hexdigest()[:8],
        "amount": round_up,
        "timestamp": str(datetime.datetime.now())
    })
    return round_up

def add_goal(name, target):
    st.session_state.goals[name] = {"target": target, "saved": 0}

def update_goal(name, amount):
    if name in st.session_state.goals:
        st.session_state.goals[name]["saved"] += amount
        st.session_state.savings -= amount

def ai_nudge():
    """Simple AI nudge simulation"""
    if st.session_state.savings < 500:
        return "💡 Tip: Try boosting round-ups to reach ₹500 faster!"
    elif st.session_state.savings < 2000:
        return "🚀 You're doing great! Stay consistent to reach your goals."
    else:
        return "🌟 Awesome! Consider creating a new goal or challenge."

def gamify_streak():
    st.session_state.streak += 1
    return f"🔥 Streak: {st.session_state.streak} days of saving!"

def invest(amount, type_):
    if st.session_state.savings >= amount:
        st.session_state.savings -= amount
        st.session_state.investments[type_] += amount
        st.success(f"Invested ₹{amount} in {type_}")
    else:
        st.error("Not enough savings to invest.")

def robo_advice():
    """Simple mock robo-advisor advice"""
    advice = []
    if st.session_state.savings < 1000:
        advice.append("Start saving at least ₹100/day to reach ₹5000 in 3 months.")
    if st.session_state.investments["ETF"] < 500:
        advice.append("Consider investing ₹500 in ETFs for steady growth.")
    if st.session_state.investments["Crypto"] < 200:
        advice.append("Small crypto investments (₹200) can diversify your portfolio.")
    return advice

# ------------------------
# Streamlit UI
# ------------------------
st.title("🌩️ CoinCloud – Smart Micro-Saving App (Premium Edition)")

menu = st.sidebar.radio("Navigate", 
    ["🏠 Home", "💳 Transactions", "🎯 Goals", "🤖 AI Insights", "🏆 Gamification", "💹 Investments", "🛡️ Insurance", "🔐 Blockchain Ledger"]
)

# ------------------------
# Home Dashboard
# ------------------------
if menu == "🏠 Home":
    st.subheader("Welcome to CoinCloud Premium!")
    st.metric("Total Savings", f"₹{st.session_state.savings:.2f}")
    st.metric("Total Investments", f"₹{sum(st.session_state.investments.values()):.2f}")
    st.write(ai_nudge())

# ------------------------
# Transactions
# ------------------------
elif menu == "💳 Transactions":
    st.subheader("Add a Transaction")
    amount = st.number_input("Enter transaction amount (₹)", min_value=1.0, step=1.0)
    if st.button("Add Transaction"):
        saved = add_transaction(amount)
        st.success(f"Transaction ₹{amount} added ✅ | Saved ₹{saved} (round-up)")
    st.write("### Past Transactions")
    st.write(st.session_state.transactions)

# ------------------------
# Goals
# ------------------------
elif menu == "🎯 Goals":
    st.subheader("Your Savings Goals")
    with st.form("goal_form"):
        name = st.text_input("Goal Name")
        target = st.number_input("Target Amount (₹)", min_value=100.0, step=100.0)
        if st.form_submit_button("Add Goal"):
            add_goal(name, target)
            st.success(f"Goal '{name}' created!")
    st.write("### Active Goals")
    for goal, data in st.session_state.goals.items():
        st.progress(min(data["saved"] / data["target"], 1.0))
        st.write(f"{goal}: Saved ₹{data['saved']} / Target ₹{data['target']}")
        if st.button(f"Add ₹100 to {goal}"):
            if st.session_state.savings >= 100:
                update_goal(goal, 100)
                st.success(f"Added ₹100 to {goal}")
            else:
                st.error("Not enough savings to allocate.")

# ------------------------
# AI Insights
# ------------------------
elif menu == "🤖 AI Insights":
    st.subheader("AI-Powered Saving Insights")
    st.write(ai_nudge())
    st.write("📊 Predictive Insight: At your current pace, you’ll reach ₹5000 in ~3 months.")
    st.write("💡 Robo-Advisor Recommendations:")
    for advice in robo_advice():
        st.write(f"- {advice}")

# ------------------------
# Gamification
# ------------------------
elif menu == "🏆 Gamification":
    st.subheader("Gamify Your Savings")
    if st.button("Log Today’s Saving Activity"):
        st.success(gamify_streak())
    st.write(f"🏅 Badges Earned: {st.session_state.streak // 5} (1 badge every 5 days)")

# ------------------------
# Investments
# ------------------------
elif menu == "💹 Investments":
    st.subheader("Invest Your Savings")
    col1, col2 = st.columns(2)
    with col1:
        etf_amt = st.number_input("Invest in ETF (₹)", min_value=0.0, step=50.0)
        if st.button("Invest in ETF"):
            invest(etf_amt, "ETF")
    with col2:
        crypto_amt = st.number_input("Invest in Crypto (₹)", min_value=0.0, step=50.0)
        if st.button("Invest in Crypto"):
            invest(crypto_amt, "Crypto")
    st.write("### Current Investments")
    st.write(st.session_state.investments)

# ------------------------
# Insurance
# ------------------------
elif menu == "🛡️ Insurance":
    st.subheader("Insurance-Backed Wallet")
    status = "Active ✅" if st.session_state.insurance["active"] else "Inactive ❌"
    st.write(f"Coverage Amount: ₹{st.session_state.insurance['coverage']}")
    st.write(f"Insurance Status: {status}")
    if st.button("Toggle Insurance"):
        st.session_state.insurance["active"] = not st.session_state.insurance["active"]

# ------------------------
# Blockchain Ledger (Mock)
# ------------------------
elif menu == "🔐 Blockchain Ledger":
    st.subheader("Immutable Savings Ledger")
    st.write("### Transaction Ledger (Blockchain Hash IDs)")
    for entry in st.session_state.ledger:
        st.write(f"🆔 {entry['id']} | 💰 ₹{entry['amount']} | ⏰ {entry['timestamp']}")
