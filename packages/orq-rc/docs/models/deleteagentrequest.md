# DeleteAgentRequest


## Fields

| Field                                                             | Type                                                              | Required                                                          | Description                                                       |
| ----------------------------------------------------------------- | ----------------------------------------------------------------- | ----------------------------------------------------------------- | ----------------------------------------------------------------- |
| `agent_key`                                                       | *str*                                                             | :heavy_check_mark:                                                | The unique key of the agent to delete                             |
| `force`                                                           | [Optional[models.Force]](../models/force.md)                      | :heavy_minus_sign:                                                | Delete even when deployments are active or have runs in progress. |