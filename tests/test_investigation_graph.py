from app.workflows.investigation_graph import create_investigation_graph


with open(
    "app/data/sample_logs/payment-service.log",
    "r",
    encoding="utf-8"
) as file:
    logs = file.read()


graph = create_investigation_graph()

result = graph.invoke({
    "logs": logs,
    "question": "Why did order ORD-1025 fail?",
    "analysis": {},
    "similar_incidents": [],
    "report": ""
})


print("Total Logs:", result["analysis"]["total_logs"])
print("Errors:", result["analysis"]["error_count"])

print("\nSimilar Incidents:")

for incident in result["similar_incidents"]:
    print(incident["incident_id"])


print("\nAI Investigation Report:\n")
print(result["report"])