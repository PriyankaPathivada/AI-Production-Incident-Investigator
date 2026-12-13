from app.agents.retrieval_agent import retrieve_incidents


with open(
    "app/data/sample_logs/payment-service.log",
    "r",
    encoding="utf-8"
) as file:
    logs = file.read()


result = retrieve_incidents(logs)

print("Total Logs:", result["analysis"]["total_logs"])
print("Errors:", result["analysis"]["error_count"])

print("\nSimilar Historical Incidents:")

for incident in result["similar_incidents"]:

    print("Incident ID:", incident["incident_id"])
    print("Service:", incident["service"])
    print("Root Cause:", incident["root_cause"])
    print("Resolution:", incident["resolution"])
    print("-" * 50)