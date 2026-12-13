## It converts raw log text into structured Python dictionaries 

import re ## regular expression library


def parse_logs(logs: str):

    parsed_logs = []

    pattern = (
        r"^(\d{4}-\d{2}-\d{2}) "
        r"(\d{2}:\d{2}:\d{2}) "
        r"(INFO|WARN|ERROR|DEBUG) "
        r"(\S+) (.*)$"
    )

    for line in logs.splitlines():

        match = re.match(pattern, line.strip())

        if match:

            parsed_logs.append({
                "timestamp": f"{match.group(1)} {match.group(2)}",
                "level": match.group(3),
                "service": match.group(4),
                "message": match.group(5)
            })

    return parsed_logs