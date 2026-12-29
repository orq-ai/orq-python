# McpHealthCheckResult


## Fields

| Field                                  | Type                                   | Required                               | Description                            |
| -------------------------------------- | -------------------------------------- | -------------------------------------- | -------------------------------------- |
| `checked_at`                           | *Optional[str]*                        | :heavy_minus_sign:                     | Time of the check, in RFC 3339 format. |
| `ok`                                   | *Optional[bool]*                       | :heavy_minus_sign:                     | Whether the check passed.              |
| `latency_ms`                           | *Optional[int]*                        | :heavy_minus_sign:                     | Duration of the check in milliseconds. |