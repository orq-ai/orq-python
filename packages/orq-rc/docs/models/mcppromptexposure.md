# McpPromptExposure


## Fields

| Field                                                            | Type                                                             | Required                                                         | Description                                                      |
| ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- | ---------------------------------------------------------------- |
| `mode`                                                           | [models.McpToolExposureMode](../models/mcptoolexposuremode.md)   | :heavy_check_mark:                                               | N/A                                                              |
| `prompt_ids`                                                     | List[*str*]                                                      | :heavy_minus_sign:                                               | `McpPrompt.selection_id` values to expose when mode is SELECTED. |