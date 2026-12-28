# RunAgentA2ATaskResponse

Response format following the Agent-to-Agent (A2A) protocol. Returned when starting or continuing an agent task execution.


## Fields

| Field                                                                        | Type                                                                         | Required                                                                     | Description                                                                  |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| `id`                                                                         | *str*                                                                        | :heavy_check_mark:                                                           | The unique ID of the created agent execution task                            |
| `context_id`                                                                 | *str*                                                                        | :heavy_check_mark:                                                           | The correlation ID for this execution (used for tracking)                    |
| `kind`                                                                       | [models.RunAgentKind](../models/runagentkind.md)                             | :heavy_check_mark:                                                           | A2A entity type identifier                                                   |
| `status`                                                                     | [models.RunAgentTaskStatus](../models/runagenttaskstatus.md)                 | :heavy_check_mark:                                                           | Current task status information                                              |
| `messages`                                                                   | List[[models.ExtendedMessage](../models/extendedmessage.md)]                 | :heavy_minus_sign:                                                           | This endpoint does not return messages.                                      |
| `metadata`                                                                   | Dict[str, *Any*]                                                             | :heavy_minus_sign:                                                           | Task metadata containing workspace_id and trace_id for feedback and tracking |