#!/usr/bin/env python3
"""Log analyzer for Nginx/Apache 'combined' format access logs.

Usage:
    python3 analyze.py access.log
    python3 analyze.py access.log --top 5
    python3 analyze.py access.log --json
    cat access.log | python3 analyze.py -
"""
import argparse
import json
import re
import sys
from collections import Counter

# 1.2.3.4 - - [10/Dec/2026:13:55:36 +0000] "GET /path HTTP/1.1" 200 512 "ref" "agent"
LINE_RE = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] '
    r'"(?P<method>\S+) (?P<path>\S+)[^"]*" '
    r'(?P<status>\d{3}) (?P<bytes>\d+|-)'
)


def analyze(lines):
    ips, paths, errors, statuses, hours = Counter(), Counter(), Counter(), Counter(), Counter()
    total = nbytes = bad = 0
    for line in lines:
        m = LINE_RE.match(line)
        if not m:
            bad += 1
            continue
        status = int(m["status"])
        total += 1
        nbytes += 0 if m["bytes"] == "-" else int(m["bytes"])
        ips[m["ip"]] += 1
        paths[m["path"]] += 1
        statuses[f"{status // 100}xx"] += 1
        hours[m["time"][:14]] += 1
        if status >= 500:
            errors[m["path"]] += 1
    return {
        "total_requests": total,
        "unparsed_lines": bad,
        "unique_ips": len(ips),
        "bytes_sent": nbytes,
        "status_classes": dict(sorted(statuses.items())),
        "_ips": ips, "_paths": paths, "_errors": errors, "_hours": hours,
    }


def report(r, top):
    print(f"Total requests : {r['total_requests']}")
    print(f"Unparsed lines : {r['unparsed_lines']}")
    print(f"Unique IPs     : {r['unique_ips']}")
    print(f"Data sent      : {r['bytes_sent'] / 1024 / 1024:.2f} MB")
    print("\nStatus classes:")
    for k, v in r["status_classes"].items():
        print(f"  {k}: {v}")
    for title, key in [("Top IPs", "_ips"), ("Top paths", "_paths"),
                       ("Top paths returning 5xx", "_errors"),
                       ("Busiest hours", "_hours")]:
        print(f"\n{title}:")
        items = r[key].most_common(top)
        if not items:
            print("  (none)")
        for name, count in items:
            print(f"  {count:>7}  {name}")


def main():
    ap = argparse.ArgumentParser(description="Analyze an access log.")
    ap.add_argument("logfile", help="path to log file, or - for stdin")
    ap.add_argument("--top", type=int, default=10, help="rows per section")
    ap.add_argument("--json", action="store_true", help="output JSON")
    args = ap.parse_args()

    try:
        f = sys.stdin if args.logfile == "-" else open(args.logfile, errors="replace")
    except OSError as e:
        sys.exit(f"error: {e}")
    with f:
        r = analyze(f)

    if args.json:
        out = {k: v for k, v in r.items() if not k.startswith("_")}
        out["top_ips"] = r["_ips"].most_common(args.top)
        out["top_paths"] = r["_paths"].most_common(args.top)
        out["top_5xx_paths"] = r["_errors"].most_common(args.top)
        out["busiest_hours"] = r["_hours"].most_common(args.top)
        print(json.dumps(out, indent=2))
    else:
        report(r, args.top)


if __name__ == "__main__":
    main()
