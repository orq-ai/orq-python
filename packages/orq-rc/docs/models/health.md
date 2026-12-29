# Health

Result of the health checks.


## Fields

| Field                                                                  | Type                                                                   | Required                                                               | Description                                                            |
| ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `status`                                                               | [Optional[models.McpHealthStatus]](../models/mcphealthstatus.md)       | :heavy_minus_sign:                                                     | N/A                                                                    |
| `coverage`                                                             | [Optional[models.McpHealthCoverage]](../models/mcphealthcoverage.md)   | :heavy_minus_sign:                                                     | N/A                                                                    |
| `last_checked_at`                                                      | *Optional[str]*                                                        | :heavy_minus_sign:                                                     | Time of the last check, in RFC 3339 format.                            |
| `last_healthy_at`                                                      | *Optional[str]*                                                        | :heavy_minus_sign:                                                     | Time of the last check that passed, in RFC 3339 format.                |
| `latency_ms`                                                           | *Optional[int]*                                                        | :heavy_minus_sign:                                                     | Duration of the last check in milliseconds.                            |
| `consecutive_failures`                                                 | *Optional[int]*                                                        | :heavy_minus_sign:                                                     | Failed checks in a row.                                                |
| `error_message`                                                        | *Optional[str]*                                                        | :heavy_minus_sign:                                                     | Why the last check failed.                                             |
| `recent_checks`                                                        | List[[models.McpHealthCheckResult](../models/mcphealthcheckresult.md)] | :heavy_minus_sign:                                                     | Last 48 checks, oldest first.                                          |