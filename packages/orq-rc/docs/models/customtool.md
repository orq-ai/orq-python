# CustomTool

A tool the caller executes.


## Fields

| Field                                                                        | Type                                                                         | Required                                                                     | Description                                                                  |
| ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| `cache_control`                                                              | [Optional[models.ToolsCacheControl]](../models/toolscachecontrol.md)         | :heavy_minus_sign:                                                           | Prompt-cache marker. Placed on the last block whose prefix should be cached. |
| `description`                                                                | *Optional[str]*                                                              | :heavy_minus_sign:                                                           | What the tool does.                                                          |
| `input_schema`                                                               | [models.ToolsInputSchema](../models/toolsinputschema.md)                     | :heavy_check_mark:                                                           | JSON Schema describing the tool arguments.                                   |
| `name`                                                                       | *str*                                                                        | :heavy_check_mark:                                                           | Tool name.                                                                   |