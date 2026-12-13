from app.database.db import create_table, save_incident, get_incidents
from app.agents.log_agent import analyze_logs


# Create database table
create_table()


# Read sample logs
with open(
    "app/data/sample_logs/payment-service.log",
    "r",
    encoding="utf-8"
) as file:
    logs = file.read()


# Analyze logs
analysis = analyze_logs(logs)


# Save incident
incident_id = save_incident(
    "Why did order ORD-1025 fail?",
    analysis
)

print("Incident saved successfully!")
print("Incident ID:", incident_id)


# Retrieve incidents
incidents = get_incidents()

for incident in incidents:
    print(incident)