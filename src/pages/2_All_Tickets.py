import streamlit as st

from ops_engine import process_tickets, update_ticket_status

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

st.title("🎫 All Customer Tickets")
st.subheader("Customer Support Ticket Management")

st.markdown("---")

# Search and Filters

st.subheader("🔎 Search & Filter Tickets")

search_query = st.text_input(
    "Search by Ticket ID or Customer Complaint"
)

priority_filter = st.selectbox(
    "Filter by Priority",
    ["All", "Critical", "High", "Medium", "Low"]
)

category_filter = st.selectbox(
    "Filter by Category",
    ["All", "Connectivity", "Billing", "Account", "Technical"]
)

# Apply Filters

filtered_tickets = tickets.copy()

if search_query:
    filtered_tickets = filtered_tickets[
        filtered_tickets["ticket_id"].astype(str).str.contains(search_query, case=False)
        |
        filtered_tickets["customer_complaint"].str.contains(search_query, case=False)
    ]

if priority_filter != "All":
    filtered_tickets = filtered_tickets[
        filtered_tickets["predicted_priority"] == priority_filter
    ]

if category_filter != "All":
    filtered_tickets = filtered_tickets[
        filtered_tickets["predicted_category"] == category_filter
    ]

# Priority Colour Coding

def highlight_priority(value):

    if value == "Critical":
        return "background-color: #7F1D1D; color: white;"

    elif value == "High":
        return "background-color: #9A3412; color: white;"

    elif value == "Medium":
        return "background-color: #854D0E; color: white;"

    elif value == "Low":
        return "background-color: #166534; color: white;"

    return ""

# Display Tickets

st.markdown("---")

st.subheader("📋 Customer Ticket Overview")

styled_tickets = filtered_tickets.style.map(
    highlight_priority,
    subset=["predicted_priority"]
)

st.dataframe(styled_tickets, use_container_width=True)

st.caption(
    f"Showing {len(filtered_tickets)} of {len(tickets)} tickets"
)
# =====================================
# TICKET STATUS MANAGEMENT
# =====================================

st.markdown("---")

st.markdown("## ⚙️ Update Ticket Status")

ticket_ids = tickets["ticket_id"].tolist()

selected_ticket = st.selectbox(
    "Select Ticket ID",
    ticket_ids
)

new_status = st.selectbox(
    "Choose New Status",
    ["Open", "In Progress", "Resolved"]
)

if st.button("Update Ticket Status"):

    update_ticket_status(selected_ticket, new_status)

    st.success(
        f"Ticket #{selected_ticket} updated to {new_status}!"
    )

    st.rerun()