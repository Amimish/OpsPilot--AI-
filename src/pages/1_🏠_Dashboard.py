import streamlit as st

from ops_engine import process_tickets

# Page Configuration

st.title("🤖 OpsPilot AI")
st.subheader("Intelligent Customer Support Operations")

st.markdown("---")

# Load Ticket Data

tickets, similarity_matrix = process_tickets()

st.success("OpsPilot AI Engine Connected Successfully!")

# Dashboard Metrics

total_tickets = len(tickets)

critical_tickets = (tickets["predicted_priority"] == "Critical").sum()

high_tickets = (tickets["predicted_priority"] == "High").sum()

escalated_tickets = (
    tickets["escalation_status"].isin(
        ["Immediate Escalation", "Priority Escalation"]
    )
    & (tickets["status"] != "Resolved")
).sum()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Tickets", total_tickets)

with col2:
    st.metric("Critical Tickets", critical_tickets)

with col3:
    st.metric("High Priority", high_tickets)

with col4:
    st.metric("Escalated Tickets", escalated_tickets)