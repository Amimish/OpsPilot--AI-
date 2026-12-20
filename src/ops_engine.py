import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Locate and load customer tickets

def load_tickets():

    project_folder = Path(__file__).resolve().parent.parent
    file_path = project_folder / "data" / "tickets.csv"

    return pd.read_csv(file_path)


# Ticket Classification

def classify_ticket(complaint):

    complaint = complaint.lower()

    if "payment" in complaint or "bill" in complaint or "refund" in complaint:
        return "Billing"

    elif "internet" in complaint or "connection" in complaint:
        return "Connectivity"

    elif "account" in complaint or "password" in complaint:
        return "Account"

    elif "router" in complaint or "application" in complaint:
        return "Technical"

    else:
        return "Unknown"


# Priority Assignment

def assign_priority(complaint):

    complaint = complaint.lower()

    if "payment deducted twice" in complaint or "complete outage" in complaint:
        return "Critical"

    elif ("disconnecting repeatedly" in complaint
          or "disconnects every evening" in complaint
          or "stopped working" in complaint
          or "refund not received" in complaint):
        return "High"

    elif ("unable to" in complaint
          or "extremely slow" in complaint
          or "incorrect" in complaint
          or "keeps crashing" in complaint):
        return "Medium"

    else:
        return "Low"


# Similar Ticket Detection

def find_similar_tickets(complaints):

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(complaints)

    return cosine_similarity(tfidf_matrix)


# Troubleshooting Recommendations

def recommend_solution(category):

    if category == "Connectivity":
        return "Check router connections, restart router, and inspect network signal."

    elif category == "Billing":
        return "Verify payment history and check the latest invoice."

    elif category == "Account":
        return "Verify account credentials and initiate password recovery if needed."

    elif category == "Technical":
        return "Restart the device and check for software or hardware issues."

    else:
        return "Escalate ticket to customer support for manual investigation."


# Escalation Engine

def check_escalation(priority):

    if priority == "Critical":
        return "Immediate Escalation"

    elif priority == "High":
        return "Priority Escalation"

    elif priority == "Medium":
        return "Monitor Ticket"

    else:
        return "Normal Processing"


# Escalation Summary Generator

def generate_escalation_summary(ticket):

    return f"""
TICKET ESCALATION SUMMARY
-------------------------
Ticket ID: {ticket['ticket_id']}
Customer Complaint: {ticket['customer_complaint']}
Category: {ticket['predicted_category']}
Priority: {ticket['predicted_priority']}
Escalation Status: {ticket['escalation_status']}
Recommended Solution: {ticket['recommended_solution']}
"""


# Main Processing Function

def process_tickets():

    tickets = load_tickets()

    tickets["predicted_category"] = tickets["customer_complaint"].apply(classify_ticket)

    tickets["predicted_priority"] = tickets["customer_complaint"].apply(assign_priority)

    tickets["recommended_solution"] = tickets["predicted_category"].apply(recommend_solution)

    tickets["escalation_status"] = tickets["predicted_priority"].apply(check_escalation)

    similarity_matrix = find_similar_tickets(
        tickets["customer_complaint"].tolist()
    )

    return tickets, similarity_matrix
# =====================================
# UPDATE TICKET STATUS
# =====================================

def update_ticket_status(ticket_id, new_status):

    valid_statuses = ["Open", "In Progress", "Resolved"]

    if new_status not in valid_statuses:
        raise ValueError("Invalid ticket status")

    project_folder = Path(__file__).resolve().parent.parent
    file_path = project_folder / "data" / "tickets.csv"

    tickets = pd.read_csv(file_path)

    if ticket_id not in tickets["ticket_id"].values:
        raise ValueError("Ticket ID not found")

    tickets.loc[
        tickets["ticket_id"] == ticket_id,
        "status"
    ] = new_status

    tickets.to_csv(file_path, index=False)

    return True