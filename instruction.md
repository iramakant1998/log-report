Your task is to analyze the Apache-style access log located at:

/app/access.log

Create a JSON file named:

/app/report.json

The JSON object must contain exactly the following fields:

- total_requests
  The total number of log entries.

- unique_ips
  The number of distinct client IP addresses appearing in the log.

- top_path
  The request path that appears most frequently in the log.

Example format:

{
  "total_requests": 6,
  "unique_ips": 3,
  "top_path": "/index.html"
}

The output must be valid JSON and written to /app/report.json.