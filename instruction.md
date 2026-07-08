# Log Report

An Apache-style access log is available at:

`/app/access.log`

Your task is to analyze the log and generate a JSON report.

## Requirements

1. Read the input file located at `/app/access.log`.
2. Generate a file named `/app/report.json`.
3. The output must be valid JSON.
4. The JSON object must contain exactly these fields:
   - `total_requests`
   - `unique_ips`
   - `top_path`
5. Compute the values as follows:
   - `total_requests`: Total number of log entries.
   - `unique_ips`: Number of unique client IP addresses.
   - `top_path`: The request path that appears most frequently in the log.
6. Do not modify the input file.

For the provided input log, the expected output is:

```json
{
  "total_requests": 6,
  "unique_ips": 3,
  "top_path": "/index.html"
}
```