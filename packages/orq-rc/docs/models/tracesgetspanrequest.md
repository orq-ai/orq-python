# TracesGetSpanRequest


## Fields

| Field                                                                | Type                                                                 | Required                                                             | Description                                                          |
| -------------------------------------------------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `trace_id`                                                           | *str*                                                                | :heavy_check_mark:                                                   | The ID of the trace that contains the span.                          |
| `span_id`                                                            | *str*                                                                | :heavy_check_mark:                                                   | The ID of the span within the trace.                                 |
| `all_accessible_projects`                                            | *Optional[bool]*                                                     | :heavy_minus_sign:                                                   | Spans every project the caller belongs to instead of the active one. |