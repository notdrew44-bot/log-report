An Apache-style access log is at /app/access.log. Parse it and write a JSON summary to /app/report.json.



The report must be a single JSON object with exactly these three keys:



1\. total\_requests: the number of non-empty log lines (an integer).

2\. unique\_ips: the number of distinct client IP addresses, taken as the first whitespace-separated field of each line (an integer).

3\. top\_path: the request path that appears most often, extracted from the quoted request line (a string, for example "/index.html").



Success criteria:

1\. /app/report.json exists and contains valid JSON.

2\. total\_requests is correct for the log.

3\. unique\_ips is correct for the log.

4\. top\_path is the most frequently requested path.

