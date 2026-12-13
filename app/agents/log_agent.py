##Identify ERROR logs, WARN logs. and Find affected services. Return a summary of the failures.

from app.services.log_parser import parse_logs


def analyze_logs(logs: str):

    parsed_logs = parse_logs(logs)

    errors = []
    warnings = []
    affected_services = set()

    for log in parsed_logs:

        if log["level"] == "ERROR":
            errors.append(log)
            affected_services.add(log["service"])

        elif log["level"] == "WARN":
            warnings.append(log)
            affected_services.add(log["service"])

    return {
        "total_logs": len(parsed_logs),
        "error_count": len(errors),
        "warning_count": len(warnings),
        "affected_services": sorted(affected_services),
        "errors": errors,
        "warnings": warnings
    }