# Project 1: Linux Log Analyzer (CLI)

Parses Nginx/Apache combined-format access logs and reports traffic, errors and top talkers.

## Run
```bash
python3 generate_sample_log.py > sample.log      # fake data
python3 analyze.py sample.log                    # human-readable report
python3 analyze.py sample.log --top 5 --json     # machine-readable
tail -n 1000 /var/log/nginx/access.log | python3 analyze.py -
```

## Shell one-liners (worth knowing alongside the script)
```bash
awk '{print $1}' sample.log | sort | uniq -c | sort -rn | head      # top IPs
awk '{print $9}' sample.log | sort | uniq -c | sort -rn             # status codes
grep ' 50[0-9] ' sample.log | awk '{print $7}' | sort | uniq -c | sort -rn
```

## Extension ideas
- Add `--since` / `--until` time filters
- Support `.gz` rotated logs
- Flag IPs with unusually high 4xx rates (basic brute-force detection)
- Add unit tests with pytest, then wire them into the CI pipeline in project 7
