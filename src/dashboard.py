import streamlit as st
import plotly.express as px
import pandas as pd

from ops_engine import process_tickets


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="OpsPilot AI | Command Center",
    page_icon="🤖",
    layout="wide"
)


# =====================================
# LOAD DATA
# =====================================

tickets, similarity_matrix = process_tickets()


# =====================================
# DASHBOARD STYLING
# =====================================

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: #E2E8F0;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #F8FAFC;
}

.stMetric {
    background: linear-gradient(145deg, #17243B, #111C30);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #263650;
}

.stMetric label {
    color: #94A3B8 !important;
}

.stMetric [data-testid="stMetricValue"] {
    color: #38BDF8;
    font-weight: bold;
}

.stDataFrame {
    border: 1px solid #263650;
    border-radius: 12px;
}

hr {
    border-color: #263650;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# DASHBOARD HEADER
# =====================================

st.title("🤖 OpsPilot AI")

st.markdown(
    "### Intelligent Client Operations Command Center"
)

st.caption("REAL-TIME TICKET MONITORING • AI-ASSISTED OPERATIONS")

st.markdown("---")

st.success("● OpsPilot AI Engine Connected Successfully")


# =====================================
# CALCULATE METRICS
# =====================================

total_tickets = len(tickets)

critical_tickets = (
    tickets["predicted_priority"] == "Critical"
).sum()

high_tickets = (
    tickets["predicted_priority"] == "High"
).sum()

escalated_tickets = tickets["escalation_status"].isin(
    ["Immediate Escalation", "Priority Escalation"]
).sum()

resolved_tickets = (
    tickets["status"].str.lower() == "resolved"
).sum()

open_tickets = (
    tickets["status"].str.lower() == "open"
).sum()


# =====================================
# KPI CARDS
# =====================================

st.markdown("## 📊 Operations Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🎫 Total Tickets", total_tickets)

with col2:
    st.metric("🔴 Critical Tickets", critical_tickets)

with col3:
    st.metric("🟢 Resolved Tickets", resolved_tickets)

with col4:
    st.metric("🚨 Escalated Tickets", escalated_tickets)


# =====================================
# PRIORITY ANALYTICS
# =====================================

st.markdown("---")

st.markdown("## 📈 Ticket Intelligence & Analytics")

chart_col1, chart_col2 = st.columns(2)

priority_order = ["Critical", "High", "Medium", "Low"]

priority_counts = (
    tickets["predicted_priority"]
    .value_counts()
    .reindex(priority_order, fill_value=0)
    .reset_index()
)

priority_counts.columns = ["Priority", "Tickets"]

with chart_col1:

    st.markdown("### Priority Distribution")

    fig_priority = px.pie(
        priority_counts,
        names="Priority",
        values="Tickets",
        hole=0.65,
        color="Priority",
        color_discrete_map={
            "Critical": "#EF4444",
            "High": "#F97316",
            "Medium": "#EAB308",
            "Low": "#22C55E"
        }
    )

    fig_priority.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        plot_bgcolor="#0B1120",
        font=dict(color="#E2E8F0"),
        showlegend=True,
        margin=dict(t=20, b=20, l=20, r=20)
    )

    st.plotly_chart(
        fig_priority,
        use_container_width=True
    )


# =====================================
# CATEGORY ANALYTICS
# =====================================

with chart_col2:

    st.markdown("### Tickets by Category")

    category_counts = (
        tickets["predicted_category"]
        .value_counts()
        .reset_index()
    )

    category_counts.columns = ["Category", "Tickets"]

    fig_category = px.bar(
        category_counts,
        x="Category",
        y="Tickets",
        text="Tickets",
        color="Category",
        color_discrete_sequence=[
            "#38BDF8",
            "#818CF8",
            "#A78BFA",
            "#2DD4BF"
        ]
    )

    fig_category.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        plot_bgcolor="#0B1120",
        font=dict(color="#E2E8F0"),
        showlegend=False,
        margin=dict(t=20, b=20, l=20, r=20),
        xaxis_title="",
        yaxis_title="Number of Tickets"
    )

    st.plotly_chart(
        fig_category,
        use_container_width=True
    )


# =====================================
# OPERATIONAL STATUS
# =====================================

st.markdown("---")

st.markdown("## ⚡ Operational Status")

status_col1, status_col2, status_col3 = st.columns(3)

with status_col1:
    st.metric("Open Tickets", open_tickets)

with status_col2:
    st.metric("Resolved Tickets", resolved_tickets)

with status_col3:
    st.metric("Total Categories", tickets["predicted_category"].nunique())


# =====================================
# TICKET SEARCH & FILTERS
# =====================================

st.markdown("---")

st.markdown("## 🔎 Ticket Management")

search_query = st.text_input(
    "Search by Ticket ID or Customer Complaint"
)

filter_col1, filter_col2 = st.columns(2)

with filter_col1:
    priority_filter = st.selectbox(
        "Filter by Priority",
        ["All", "Critical", "High", "Medium", "Low"]
    )

with filter_col2:
    category_filter = st.selectbox(
        "Filter by Category",
        ["All", "Connectivity", "Billing", "Account", "Technical"]
    )


filtered_tickets = tickets.copy()

if search_query:
    filtered_tickets = filtered_tickets[
        filtered_tickets["ticket_id"].astype(str).str.contains(
            search_query, case=False
        )
        |
        filtered_tickets["customer_complaint"].str.contains(
            search_query, case=False
        )
    ]

if priority_filter != "All":
    filtered_tickets = filtered_tickets[
        filtered_tickets["predicted_priority"] == priority_filter
    ]

if category_filter != "All":
    filtered_tickets = filtered_tickets[
        filtered_tickets["predicted_category"] == category_filter
    ]


st.markdown("### Customer Ticket Overview")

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


styled_tickets = filtered_tickets.style.map(
    highlight_priority,
    subset=["predicted_priority"]
)

st.dataframe(
    styled_tickets,
    use_container_width=True,
    hide_index=True
)

st.caption(
    f"Showing {len(filtered_tickets)} of {total_tickets} tickets"
)


# =====================================
# ESCALATION MONITORING
# =====================================

st.markdown("---")

st.markdown("## 🚨 Escalation Monitoring")

escalation_tickets = tickets[
    tickets["predicted_priority"].isin(["Critical", "High"])
]

st.metric(
    "Tickets Requiring Immediate Attention",
    len(escalation_tickets)
)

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
    use_container_width=True,
    hide_index=True
)


# =====================================
# FOOTER
# =====================================

st.markdown("---")

st.caption(
    "OpsPilot AI | Intelligent Client Operations Platform"
)