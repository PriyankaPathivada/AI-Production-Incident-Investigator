from app.agents.retrieval_agent import retrieve_incidents
from app.agents.root_cause_agent import analyze_root_cause


with open(
    "app/data/sample_logs/payment-service.log",
    "r",
    encoding="utf-8"
) as file:
    logs = file.read()


# Retrieve historical incidents
result = retrieve_incidents(logs)

# Generate AI investigation
report = analyze_root_cause(
    logs,
    result["similar_incidents"]
)

print("\nAI Investigation Report:\n")
print(report)