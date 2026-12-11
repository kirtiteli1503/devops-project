#!/usr/bin/env python3
"""Generate a fake Nginx access log for testing: python3 generate_sample_log.py > sample.log"""
import random
from datetime import datetime, timedelta

random.seed(42)
ips = [f"203.0.113.{i}" for i in range(1, 30)] + ["198.51.100.7"] * 40
paths = ["/", "/health", "/shorten", "/abc123", "/xyz789", "/login", "/admin", "/api/links"]
statuses = [200] * 80 + [301] * 8 + [404] * 7 + [500] * 3 + [502] * 2
t = datetime(2026, 12, 10, 9, 0, 0)
for _ in range(5000):
    t += timedelta(seconds=random.randint(0, 20))
    print(f'{random.choice(ips)} - - [{t:%d/%b/%Y:%H:%M:%S} +0000] '
          f'"{random.choice(["GET","GET","GET","POST"])} {random.choice(paths)} HTTP/1.1" '
          f'{random.choice(statuses)} {random.randint(100, 5000)} "-" "curl/8.0"')
