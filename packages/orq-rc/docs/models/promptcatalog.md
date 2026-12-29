# PromptCatalog

Prompts found in the last sync, omitted when listing servers. When they depend on the caller's credentials or variables, only the sync response includes them.


## Fields

| Field                                                                  | Type                                                                   | Required                                                               | Description                                                            |
| ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `prompts`                                                              | List[[models.McpPrompt](../models/mcpprompt.md)]                       | :heavy_minus_sign:                                                     | Prompts that the server offers.                                        |
| `status`                                                               | [Optional[models.McpDiscoveryStatus]](../models/mcpdiscoverystatus.md) | :heavy_minus_sign:                                                     | N/A                                                                    |