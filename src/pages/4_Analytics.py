import streamlit as st

from ops_engine import process_tickets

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

st.title("📊 Analytics & Intelligence Centre")
st.subheader("Customer Support Operations Analytics")

st.markdown("---")

# Calculate Statistics

total_tickets = len(tickets)

category_count = tickets["predicted_category"].value_counts()

priority_count = tickets["predicted_priority"].value_counts()

escalation_count = tickets["escalation_status"].value_counts()

escalated_tickets = tickets[
    tickets["predicted_priority"].isin(["Critical", "High"])
]

# KPI Metrics

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Tickets", total_tickets)

with col2:
    st.metric("Categories", tickets["predicted_category"].nunique())

with col3:
    st.metric("Escalated Tickets", len(escalated_tickets))

# Category Analysis

st.markdown("---")

st.subheader("📂 Tickets by Category")

st.bar_chart(category_count)

# Priority Analysis

st.markdown("---")

st.subheader("🎯 Priority Distribution")

st.bar_chart(priority_count)

# Escalation Analysis

st.markdown("---")

st.subheader("🚨 Escalation Status Distribution")

st.bar_chart(escalation_count)

# Detailed Analytics

st.markdown("---")

st.subheader("📋 Category Statistics")

st.dataframe(
    category_count.reset_index(),
    use_container_width=True
)

st.subheader("📋 Priority Statistics")

st.dataframe(
    priority_count.reset_index(),
    use_container_width=True
)