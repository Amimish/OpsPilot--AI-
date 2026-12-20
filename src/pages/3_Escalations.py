import streamlit as st

from ops_engine import process_tickets
from ops_engine import generate_escalation_summary

# Page Styling

st.markdown("""
<style>
.stApp {
    background-color: #0B1120;
    color: #E2E8F0;
}

h1, h2, h3 {
    color: #F8FAFC;
}
</style>
""", unsafe_allow_html=True)

# Load Ticket Data

tickets, similarity_matrix = process_tickets()

# Page Heading

st.title("🚨 Escalation Command Centre")
st.subheader("Monitor and Manage High-Priority Customer Complaints")

st.markdown("---")

# Identify Critical and High Priority Tickets

escalation_tickets = tickets[
    tickets["predicted_priority"].isin(["Critical", "High"])
]

critical_count = (
    escalation_tickets["predicted_priority"] == "Critical"
).sum()

high_count = (
    escalation_tickets["predicted_priority"] == "High"
).sum()

# Escalation Metrics

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Escalations", len(escalation_tickets))

with col2:
    st.metric("Critical Tickets", critical_count)

with col3:
    st.metric("High Priority Tickets", high_count)

# Escalation Overview

st.markdown("---")

st.subheader("📋 Tickets Requiring Attention")

st.dataframe(
    escalation_tickets[
        [
            "ticket_id",
            "customer_complaint",
            "predicted_category",
            "predicted_priority",
            "escalation_status",
            "recommended_solution"
        ]
    ],
    use_container_width=True
)

# Escalation Summary Generator

st.markdown("---")

st.subheader("📝 Generate Escalation Summary")

ticket_ids = escalation_tickets["ticket_id"].tolist()

selected_ticket = st.selectbox(
    "Select a Ticket ID",
    ticket_ids
)

ticket_details = escalation_tickets[
    escalation_tickets["ticket_id"] == selected_ticket
].iloc[0]

if st.button("Generate Summary"):

    summary = generate_escalation_summary(ticket_details)

    st.text_area(
        "Escalation Report",
        summary,
        height=250
    )