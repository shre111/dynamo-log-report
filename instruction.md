# Access log summary report

There is an Apache-style access log at `/app/access.log` in your working
directory. Each line is one request and begins with the client's IP address,
for example:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

Parse the log and write a summary to `/app/report.json` as a single JSON
object with exactly these three fields:

- `total_requests` (integer): the number of requests in the log — one per
  non-empty line.
- `unique_ips` (integer): the number of distinct client IP addresses (the
  first whitespace-separated field on each line).
- `top_path` (string): the request path (the path in the quoted request line,
  e.g. `/index.html`) that appears most often. If more than one path ties for
  the most requests, any one of them is acceptable.

Example shape (values illustrative, not the answer):

```json
{"total_requests": 10, "unique_ips": 4, "top_path": "/index.html"}
```

## Success criteria

1. A JSON object is saved to `/app/report.json`.
2. `total_requests` equals the number of requests in the log.
3. `unique_ips` equals the number of distinct client IP addresses.
4. `top_path` equals the most-requested path in the log.
