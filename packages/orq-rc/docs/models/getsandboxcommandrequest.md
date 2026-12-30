# GetSandboxCommandRequest


## Fields

| Field                                                                 | Type                                                                  | Required                                                              | Description                                                           |
| --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `sandbox_id`                                                          | *str*                                                                 | :heavy_check_mark:                                                    | N/A                                                                   |
| `command_id`                                                          | *str*                                                                 | :heavy_check_mark:                                                    | N/A                                                                   |
| `last_event_id`                                                       | *Optional[int]*                                                       | :heavy_minus_sign:                                                    | Last event received when reconnecting with Accept: text/event-stream. |