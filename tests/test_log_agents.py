## to test the log_agents 
## to run in directory way use this command python -m foldername.filename.py 
from app.agents.log_agent import analyze_logs

with open(
    "app/data/sample_logs/payment-service.log",
    "r",
    encoding="utf-8"
) as file:
    logs = file.read()

result = analyze_logs(logs)

print("Total Logs:", result["total_logs"])
print("Errors:", result["error_count"])
print("Warnings:", result["warning_count"])
print("Affected Services:", result["affected_services"])

for error in result["errors"]:
    print("ERROR:", error["message"])