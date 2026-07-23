Analyze the Apache-style access log located at `/app/access.log`.

Create a JSON report at `/app/report.json` containing exactly these fields:

- `total_requests`: the total number of requests in the log.
- `unique_ips`: the number of unique client IP addresses.
- `top_path`: the request path that appears most frequently.

The output must be valid JSON.