from app.services.log_parser import parse_logs

with open(
    "app/data/sample_logs/payment-service.log",
    "r",
    encoding="utf-8"
) as file:

    logs = file.read()

result = parse_logs(logs)

for log in result:
    print(log)
