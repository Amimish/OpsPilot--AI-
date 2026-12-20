import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Locate our customer ticket dataset
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "tickets.csv"

# Read customer tickets
tickets = pd.read_csv(file_path)

# Display project information
print("================================")
print("       OPSPILOT AI")
print("   Customer Support System")
print("================================")

print("\nTotal tickets:", len(tickets))

print("\nCustomer Tickets:")
print(tickets.head())

print("\nTicket Categories:")
print(tickets["category"].value_counts())
# Basic ticket classification

def classify_ticket(complaint):

    complaint = complaint.lower()

    # Check specific billing issues first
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


print("\nTesting AI classification:")

test_complaint = "My internet keeps disconnecting"

result = classify_ticket(test_complaint)

print("Customer complaint:", test_complaint)
print("Predicted category:", result)
# Classify all customer tickets automatically

tickets["predicted_category"] = tickets["customer_complaint"].apply(classify_ticket)

print("\nAll Tickets with Predicted Categories:")
print(tickets[["ticket_id", "customer_complaint", "predicted_category"]])
# Automatic ticket priority assignment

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
    # Assign priority to all customer tickets

tickets["predicted_priority"] = tickets["customer_complaint"].apply(assign_priority)

print("\nTickets with Automatically Assigned Priorities:")
print(tickets[["ticket_id", "customer_complaint", "predicted_priority"]])
# Duplicate Ticket Detection

def find_similar_tickets(complaints):

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(complaints)

    similarity_matrix = cosine_similarity(tfidf_matrix)

    return similarity_matrix

# Identify potentially related tickets

def detect_duplicates(similarity_matrix, threshold=0.15):

    print("\nPOTENTIAL RELATED TICKETS")
    print("=========================")

    for i in range(len(similarity_matrix)):

        for j in range(i + 1, len(similarity_matrix)):

            score = similarity_matrix[i][j]

            if score >= threshold:

                ticket_1 = tickets.iloc[i]["ticket_id"]
                ticket_2 = tickets.iloc[j]["ticket_id"]

                print(f"\nTicket {ticket_1} <-> Ticket {ticket_2}")
                print(f"Similarity: {score:.0%}")
# Test duplicate ticket detection

similarity_results = find_similar_tickets(
    tickets["customer_complaint"].tolist()
)

print("\nTicket Similarity Scores:")

print(similarity_results.round(2))
# Run duplicate detection

detect_duplicates(similarity_results)
# AI Troubleshooting Recommendation Engine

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
# Generate recommendations for all tickets

tickets["recommended_solution"] = tickets["predicted_category"].apply(recommend_solution)

print("\nAI Troubleshooting Recommendations:")
print(tickets[["ticket_id", "customer_complaint", "recommended_solution"]])
# Automated Ticket Escalation Engine

def check_escalation(priority):

    if priority == "Critical":
        return "Immediate Escalation"

    elif priority == "High":
        return "Priority Escalation"

    elif priority == "Medium":
        return "Monitor Ticket"

    else:
        return "Normal Processing"
    # Apply escalation rules to all tickets

tickets["escalation_status"] = tickets["predicted_priority"].apply(check_escalation)

print("\nTicket Escalation Report:")

print(tickets[[
    "ticket_id",
    "customer_complaint",
    "predicted_priority",
    "escalation_status"
]])
def generate_escalation_summary(ticket):

    summary = f"""
    TICKET ESCALATION SUMMARY
    -------------------------
    Ticket ID: {ticket['ticket_id']}
    Customer Complaint: {ticket['customer_complaint']}
    Category: {ticket['predicted_category']}
    Priority: {ticket['predicted_priority']}
    Escalation Status: {ticket['escalation_status']}
    Recommended Solution: {ticket['recommended_solution']}
    """

    return summary
print("\nGENERATED ESCALATION SUMMARIES")
print("==============================")

for index, ticket in tickets.iterrows():

    if ticket["escalation_status"] in ["Immediate Escalation", "Priority Escalation"]:

        print(generate_escalation_summary(ticket))
        print("\n========== OPSPILOT ANALYTICS ==========")

total_tickets = len(tickets)

priority_counts = tickets["predicted_priority"].value_counts()

critical = priority_counts.get("Critical", 0)
high = priority_counts.get("High", 0)
medium = priority_counts.get("Medium", 0)
low = priority_counts.get("Low", 0)

escalated = tickets["escalation_status"].isin(
    ["Immediate Escalation", "Priority Escalation"]
).sum()

print(f"\nTotal Tickets: {total_tickets}")
print(f"Critical Tickets: {critical}")
print(f"High Priority Tickets: {high}")
print(f"Medium Priority Tickets: {medium}")
print(f"Low Priority Tickets: {low}")

print(f"\nTickets Requiring Escalation: {escalated}")

print("========================================")