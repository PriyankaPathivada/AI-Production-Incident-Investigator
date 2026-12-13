import json

with open(
    "app/data/sample_logs/historical_incidents/incidents.json",
    "r",
    encoding="utf-8"
) as file:

    incidents = json.load(file)

print("Total Historical Incidents:", len(incidents))

for incident in incidents:
    print(
        incident["incident_id"],
        incident["service"],
        incident["error_type"]
    )