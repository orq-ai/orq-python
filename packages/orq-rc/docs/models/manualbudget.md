# ManualBudget


## Fields

| Field                                                          | Type                                                           | Required                                                       | Description                                                    |
| -------------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------- |
| `budget_tokens`                                                | *int*                                                          | :heavy_check_mark:                                             | Tokens the model may spend thinking. Must be below max_tokens. |
| `type`                                                         | [models.ThinkingType](../models/thinkingtype.md)               | :heavy_check_mark:                                             | Block type.                                                    |