import json
import re
from collections import Counter

ips = set()
paths = Counter()
total_requests = 0

with open("/app/access.log") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        total_requests += 1
        ips.add(line.split()[0])
        match = re.search(r'"[A-Z]+ (\S+) HTTP/[^"]*"', line)
        if match:
            paths[match.group(1)] += 1

with open("/app/report.json", "w") as out:
    json.dump(
        {
            "total_requests": total_requests,
            "unique_ips": len(ips),
            "top_path": paths.most_common(1)[0][0],
        },
        out,
    )
